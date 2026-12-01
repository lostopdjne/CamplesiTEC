"""
impressora.py — envio por Bluetooth LE para a D400 (Home Assistant)

Sequência de conexão validada na bancada em 16/11/2026. A D400 é dual-mode
(BLE + Bluetooth clássico/SPP). O "connect" comum do BlueZ abria o clássico, pedia
pareamento e derrubava a conexão. O que funciona de forma estável:
  1. achar a impressora numa busca BLE (bleak);
  2. num bluetoothctl aberto: "agent off" e alternar o bearer preferido
     last-seen -> le. A troca dispara a conexão BLE, sem pareamento;
  3. bleak usa essa conexão: MTU 516 negociado, pacotes de 180 bytes,
     escrita sem confirmação na característica 2af1 (serviço 18f0), pausa de 8 ms.
     Resultado: etiqueta de 120 KB em cerca de 6,6 s.
O bluetoothctl fica aberto até o fim do envio e depois é encerrado.
"""
import asyncio
import logging
import time

from bleak import BleakClient, BleakScanner

log = logging.getLogger("d400.ble")

TAMANHO_MAX_PACOTE = 180      # validado; acima disso não foi testado
TAMANHO_MIN_PACOTE = 20       # MTU padrão (23) menos 3


class ImpressoraIndisponivel(Exception):
    """A D400 não apareceu na busca BLE (desligada, longe ou presa a outro aparelho)."""


class FalhaImpressao(Exception):
    """Conectou ou tentou conectar, mas o envio não terminou depois de todas as tentativas."""


class ImpressoraD400:
    def __init__(self, opcoes):
        self.mac = opcoes["mac"].upper()
        self.caracteristica = opcoes["caracteristica"].lower()
        self.pausa_pacote_s = opcoes["pausa_pacote_ms"] / 1000
        self.pausa_etiquetas_s = opcoes["pausa_entre_etiquetas_s"]
        self.tentativas = opcoes["tentativas"]
        self.busca_s = opcoes["busca_s"]
        self.trava = asyncio.Lock()        # um trabalho por vez; os demais esperam na fila
        self.ultimo_trabalho = None        # resumo do último envio (para /status)

    @property
    def ocupada(self):
        return self.trava.locked()

    async def procurar(self):
        """Busca BLE. Devolve o dispositivo ou None."""
        return await BleakScanner.find_device_by_address(self.mac, timeout=self.busca_s)

    async def _abrir_bluetoothctl(self):
        proc = await asyncio.create_subprocess_exec(
            "bluetoothctl", stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.DEVNULL, stderr=asyncio.subprocess.DEVNULL)
        await asyncio.sleep(1)
        for comando, espera in (("agent off", 1),
                                (f"bearer {self.mac} last-seen", 2),
                                (f"bearer {self.mac} le", 8)):
            proc.stdin.write((comando + "\n").encode())
            await proc.stdin.drain()
            await asyncio.sleep(espera)
        return proc

    @staticmethod
    async def _fechar_bluetoothctl(proc):
        try:
            proc.stdin.write(b"quit\n")
            await proc.stdin.drain()
            await asyncio.wait_for(proc.wait(), timeout=5)
        except Exception:                                   # noqa: BLE001 — encerrar a qualquer custo
            try:
                proc.kill()
            except ProcessLookupError:
                pass

    async def _enviar_etiqueta(self, cliente, dados, tamanho):
        for inicio in range(0, len(dados), tamanho):
            await cliente.write_gatt_char(self.caracteristica, dados[inicio:inicio + tamanho],
                                          response=False)
            if self.pausa_pacote_s:
                await asyncio.sleep(self.pausa_pacote_s)

    async def imprimir(self, trabalhos, referencia="-"):
        """
        Envia uma lista de etiquetas (bytes TSPL, uma por item) numa única conexão.
        Em falha, tenta de novo a partir da primeira etiqueta que não terminou de ser
        enviada, para não repetir as que já saíram.
        """
        async with self.trava:
            inicio = time.monotonic()
            enviadas = 0
            ultimo_erro = None
            for tentativa in range(1, self.tentativas + 1):
                dispositivo = await self.procurar()
                if dispositivo is None:
                    if enviadas == 0:
                        raise ImpressoraIndisponivel(
                            "A impressora D400 não foi encontrada no Bluetooth: está desligada, "
                            "longe do Raspberry ou conectada a outro aparelho (PC/celular).")
                    ultimo_erro = "impressora sumiu do Bluetooth no meio do trabalho"
                    log.warning("[%s] tentativa %d: %s", referencia, tentativa, ultimo_erro)
                    await asyncio.sleep(3)
                    continue
                proc = await self._abrir_bluetoothctl()
                try:
                    async with BleakClient(dispositivo, timeout=20) as cliente:
                        try:
                            await cliente._backend._acquire_mtu()   # BlueZ: lê o MTU negociado
                        except Exception:                           # noqa: BLE001
                            pass
                        tamanho = max(TAMANHO_MIN_PACOTE,
                                      min(cliente.mtu_size - 3, TAMANHO_MAX_PACOTE))
                        log.info("[%s] conectado (tentativa %d), MTU %d, pacote %d B, "
                                 "etiquetas %d/%d já enviadas", referencia, tentativa,
                                 cliente.mtu_size, tamanho, enviadas, len(trabalhos))
                        while enviadas < len(trabalhos):
                            await self._enviar_etiqueta(cliente, trabalhos[enviadas], tamanho)
                            enviadas += 1
                            if enviadas < len(trabalhos) and self.pausa_etiquetas_s:
                                await asyncio.sleep(self.pausa_etiquetas_s)
                        await asyncio.sleep(3)      # deixa o buffer da impressora esvaziar
                    duracao = round(time.monotonic() - inicio, 1)
                    self.ultimo_trabalho = {"referencia": referencia, "etiquetas": enviadas,
                                            "tempo_s": duracao, "ok": True,
                                            "quando": time.strftime("%Y-%m-%d %H:%M:%S")}
                    log.info("[%s] %d etiqueta(s) enviada(s) em %.1f s", referencia, enviadas, duracao)
                    return {"etiquetas": enviadas, "tempo_s": duracao, "tentativas": tentativa}
                except Exception as erro:                   # noqa: BLE001 — registra e tenta de novo
                    ultimo_erro = f"{type(erro).__name__}: {erro}"
                    log.warning("[%s] tentativa %d falhou: %s", referencia, tentativa, ultimo_erro)
                finally:
                    await self._fechar_bluetoothctl(proc)
                await asyncio.sleep(3)
            self.ultimo_trabalho = {"referencia": referencia, "etiquetas": enviadas, "ok": False,
                                    "erro": ultimo_erro,
                                    "quando": time.strftime("%Y-%m-%d %H:%M:%S")}
            raise FalhaImpressao(
                f"Falha ao imprimir depois de {self.tentativas} tentativa(s): {ultimo_erro}. "
                f"Etiquetas enviadas: {enviadas} de {len(trabalhos)}.")
