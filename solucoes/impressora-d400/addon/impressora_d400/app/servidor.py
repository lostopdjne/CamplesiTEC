#!/usr/bin/env python3
"""
servidor.py — API HTTP do add-on Impressora D400 (Home Assistant) — V1.0

Recebe um PDF (etiquetas do Mercado Livre ou qualquer PDF 10x15) e imprime cada
página como uma etiqueta na térmica D400, via Bluetooth LE.


  GET  /saude                 -> o servidor está de pé (não usa Bluetooth)
  GET  /status                -> busca a impressora no Bluetooth (disponível/indisponível/ocupada)
  POST /imprimir              -> imprime um PDF
         corpo application/pdf (o próprio arquivo), ou
         corpo JSON {"arquivo": "/media/mlenvios/x.pdf", "copias": 1, "origem": "...", "ref": "..."}
         parâmetros de URL opcionais: copias, origem, ref
  POST /teste                 -> imprime o padrão de teste
Todas as respostas são JSON com "ok" e "mensagem" (texto pronto para o WhatsApp).
Se a opção "token" estiver preenchida, exige o cabeçalho X-Token (ou ?token=).
"""
import asyncio
import json
import logging
import os
import tempfile

from aiohttp import web

import etiqueta
from impressora import FalhaImpressao, ImpressoraD400, ImpressoraIndisponivel

VERSAO = "1.0"
ARQUIVO_OPCOES = "/data/options.json"
PORTA = 8099
PASTAS_PERMITIDAS = ("/media/", "/share/")      # mapeadas somente leitura no add-on
LIMITE_UPLOAD = 25 * 1024 * 1024               # 25 MB
MAX_COPIAS = 5

OPCOES_PADRAO = {
    "mac": "00:00:00:00:00:00",
    "caracteristica": "00002af1-0000-1000-8000-00805f9b34fb",
    "largura_mm": 100,
    "altura_mm": 150,
    "gap_mm": 2,
    "pausa_pacote_ms": 8,
    "pausa_entre_etiquetas_s": 4,
    "tentativas": 3,
    "busca_s": 15,
    "max_paginas": 50,
    "token": "",
}

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("d400")


def carregar_opcoes():
    opcoes = dict(OPCOES_PADRAO)
    try:
        with open(ARQUIVO_OPCOES, encoding="utf-8") as arquivo:
            opcoes.update({k: v for k, v in json.load(arquivo).items() if v is not None})
    except FileNotFoundError:
        log.warning("%s não encontrado; usando opções padrão", ARQUIVO_OPCOES)
    return opcoes


def resposta(ok, mensagem, status=200, **extra):
    return web.json_response({"ok": ok, "mensagem": mensagem, **extra}, status=status)


def plural(n, singular, plural_):
    return f"{n} {singular if n == 1 else plural_}"


class Api:
    def __init__(self, opcoes):
        self.opcoes = opcoes
        self.impressora = ImpressoraD400(opcoes)

    # ---------- segurança ----------
    @web.middleware
    async def exigir_token(self, request, handler):
        token = self.opcoes.get("token") or ""
        if token and request.path != "/saude":
            recebido = request.headers.get("X-Token") or request.query.get("token")
            if recebido != token:
                return resposta(False, "Token inválido para a impressora D400.", 401, erro="token")
        return await handler(request)

    # ---------- endpoints ----------
    async def saude(self, _request):
        return resposta(True, "Add-on Impressora D400 ativo.", versao=VERSAO,
                        ocupada=self.impressora.ocupada)

    async def status(self, _request):
        if self.impressora.ocupada:      # conectada e imprimindo: não anuncia no Bluetooth
            return resposta(True, "A impressora D400 está imprimindo agora.", impressora="ocupada",
                            versao=VERSAO, ultimo_trabalho=self.impressora.ultimo_trabalho)
        dispositivo = await self.impressora.procurar()
        if dispositivo is None:
            return resposta(True, "A impressora D400 não foi encontrada no Bluetooth: está desligada, "
                            "longe do Raspberry ou conectada a outro aparelho.",
                            impressora="indisponivel", versao=VERSAO,
                            ultimo_trabalho=self.impressora.ultimo_trabalho)
        return resposta(True, "A impressora D400 está ligada e disponível.", impressora="disponivel",
                        versao=VERSAO, ultimo_trabalho=self.impressora.ultimo_trabalho)

    async def imprimir(self, request):
        parametros = dict(request.query)
        tipo = request.content_type
        temporario = None
        try:
            if tipo == "application/json":
                try:
                    corpo = await request.json()
                except json.JSONDecodeError:
                    return resposta(False, "JSON inválido.", 400, erro="json")
                parametros.update({k: v for k, v in corpo.items() if k != "arquivo"})
                caminho = os.path.realpath(str(corpo.get("arquivo", "")))
                if not caminho.startswith(PASTAS_PERMITIDAS):
                    return resposta(False, "O arquivo precisa estar em /media ou /share.", 400,
                                    erro="caminho")
                if not os.path.isfile(caminho):
                    return resposta(False, "Arquivo PDF não encontrado.", 404, erro="arquivo")
            else:
                dados = await request.read()
                if not dados.startswith(b"%PDF"):
                    return resposta(False, "O conteúdo enviado não é um PDF.", 400, erro="pdf")
                with tempfile.NamedTemporaryFile(prefix="d400_", suffix=".pdf", delete=False) as arq:
                    arq.write(dados)
                    temporario = caminho = arq.name

            try:
                copias = int(parametros.get("copias", 1))
            except (TypeError, ValueError):
                copias = 1
            copias = min(max(copias, 1), MAX_COPIAS)
            referencia = f"{parametros.get('origem', 'api')}:{parametros.get('ref', '-')}"

            try:
                imagens, paginas = await asyncio.to_thread(
                    etiqueta.imagens_do_pdf, caminho, self.opcoes["largura_mm"],
                    self.opcoes["altura_mm"], self.opcoes["max_paginas"])
            except etiqueta.PdfInvalido as erro:
                log.warning("[%s] PDF inválido: %s", referencia, erro)
                return resposta(False, f"Não consegui ler o PDF: {erro}", 400, erro="pdf")
            if not imagens:
                return resposta(False, "O PDF não tem nada para imprimir (páginas em branco).", 400,
                                erro="vazio", paginas_pdf=paginas)

            trabalhos = [etiqueta.comando_tspl(img, self.opcoes["largura_mm"],
                                               self.opcoes["altura_mm"], self.opcoes["gap_mm"])
                         for img in imagens] * copias
            log.info("[%s] %d página(s) no PDF, %d etiqueta(s) a imprimir", referencia, paginas,
                     len(trabalhos))
            return await self._enviar(trabalhos, referencia, paginas_pdf=paginas)
        finally:
            if temporario and os.path.exists(temporario):
                os.remove(temporario)

    async def teste(self, _request):
        img = etiqueta.imagem_teste(self.opcoes["largura_mm"], self.opcoes["altura_mm"])
        trabalho = etiqueta.comando_tspl(img, self.opcoes["largura_mm"], self.opcoes["altura_mm"],
                                         self.opcoes["gap_mm"])
        return await self._enviar([trabalho], "teste:-")

    async def _enviar(self, trabalhos, referencia, **extra):
        try:
            resultado = await self.impressora.imprimir(trabalhos, referencia)
        except ImpressoraIndisponivel as erro:
            log.warning("[%s] %s", referencia, erro)
            return resposta(False, f"🖨️❌ {erro}", 503, erro="impressora_indisponivel", **extra)
        except FalhaImpressao as erro:
            log.error("[%s] %s", referencia, erro)
            return resposta(False, f"🖨️⚠️ {erro}", 500, erro="falha_impressao", **extra)
        n = resultado["etiquetas"]
        return resposta(True, f"🖨️ {plural(n, 'etiqueta impressa', 'etiquetas impressas')} na D400 "
                        f"({resultado['tempo_s']} s).", **resultado, **extra)


def criar_app(opcoes):
    api = Api(opcoes)
    app = web.Application(client_max_size=LIMITE_UPLOAD, middlewares=[api.exigir_token])
    app.add_routes([web.get("/saude", api.saude),
                    web.get("/status", api.status),
                    web.post("/imprimir", api.imprimir),
                    web.post("/teste", api.teste)])
    app["api"] = api
    return app


if __name__ == "__main__":
    opcoes = carregar_opcoes()
    log.info("Impressora D400 V%s — MAC %s, etiqueta %dx%d mm, porta %d%s", VERSAO, opcoes["mac"],
             opcoes["largura_mm"], opcoes["altura_mm"], PORTA,
             ", com token" if opcoes.get("token") else "")
    web.run_app(criar_app(opcoes), host="0.0.0.0", port=PORTA, print=None)
