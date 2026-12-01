"""
etiqueta.py — conversão PDF → imagem → comandos TSPL (Impressora D400, Home Assistant)

Sem dependência de Bluetooth nem de servidor HTTP, para poder ser testado sozinho.

Regras validadas na bancada em 16/11/2026 (etiqueta real do Mercado Livre impressa):
- A D400 entende TSPL (ZPL não imprime nada).
- Etiqueta 100 x 150 mm, 203 dpi = 8 pontos/mm -> imagem de 800 x 1200 pontos.
- Comando BITMAP com 1 bit por ponto; no modo "1" do Pillow o bit 1 é branco,
  que é exatamente o que o TSPL espera (1 = não imprime). Sem inversão.
- PDF renderizado a 300 dpi em tons de cinza, margem branca cortada, girado se
  estiver deitado, redimensionado para caber e convertido sem pontilhado
  (limiar fixo), para manter código de barras e QR nítidos.
"""
import glob
import os
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont, ImageOps

PONTOS_POR_MM = 8          # 203 dpi
MARGEM_PONTOS = 8          # folga em cada lado ao encaixar o PDF na etiqueta
LIMIAR_RECORTE = 40        # cinza (0-255, invertido) acima disso conta como conteúdo
RESOLUCAO_PDF = 300        # dpi usados para renderizar o PDF


class PdfInvalido(Exception):
    """O arquivo recebido não é um PDF legível."""


def tamanho_pontos(largura_mm, altura_mm):
    return largura_mm * PONTOS_POR_MM, altura_mm * PONTOS_POR_MM


def contar_paginas(caminho_pdf):
    """Lê o número de páginas com o pdfinfo (poppler)."""
    try:
        saida = subprocess.run(["pdfinfo", caminho_pdf], capture_output=True,
                               text=True, timeout=30, check=True).stdout
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as erro:
        raise PdfInvalido(f"pdfinfo não conseguiu ler o arquivo: {erro}") from erro
    for linha in saida.splitlines():
        if linha.startswith("Pages:"):
            return int(linha.split(":", 1)[1].strip())
    raise PdfInvalido("pdfinfo não informou o número de páginas")


def renderizar_pagina(caminho_pdf, pagina):
    """Renderiza UMA página (1 = primeira) em tons de cinza, a 300 dpi."""
    with tempfile.TemporaryDirectory(prefix="d400_") as pasta:
        base = os.path.join(pasta, "pag")
        try:
            subprocess.run(["pdftoppm", "-r", str(RESOLUCAO_PDF), "-f", str(pagina),
                            "-l", str(pagina), "-gray", "-png", caminho_pdf, base],
                           capture_output=True, timeout=60, check=True)
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as erro:
            raise PdfInvalido(f"pdftoppm falhou na página {pagina}: {erro}") from erro
        arquivos = sorted(glob.glob(base + "*.png"))
        if not arquivos:
            raise PdfInvalido(f"pdftoppm não gerou imagem da página {pagina}")
        with Image.open(arquivos[0]) as img:
            return img.convert("L")


def encaixar(img, largura, altura):
    """
    Corta a margem branca, deixa em pé e centraliza na etiqueta.
    Devolve None se a página estiver em branco (nada para imprimir).
    """
    caixa = ImageOps.invert(img).point(lambda p: 255 if p > LIMIAR_RECORTE else 0).getbbox()
    if not caixa:
        return None
    img = img.crop(caixa)
    if img.width > img.height:                      # etiqueta deitada -> em pé
        img = img.rotate(90, expand=True)
    escala = min((largura - 2 * MARGEM_PONTOS) / img.width,
                 (altura - 2 * MARGEM_PONTOS) / img.height)
    novo = (max(1, int(img.width * escala)), max(1, int(img.height * escala)))
    img = img.resize(novo, Image.LANCZOS)
    tela = Image.new("L", (largura, altura), 255)
    tela.paste(img, ((largura - img.width) // 2, (altura - img.height) // 2))
    return tela


def imagens_do_pdf(caminho_pdf, largura_mm, altura_mm, max_paginas):
    """
    Converte todas as páginas (até max_paginas) em imagens prontas para a etiqueta.
    Retorna (lista_de_imagens, total_de_paginas_do_pdf). Páginas em branco são puladas.
    """
    largura, altura = tamanho_pontos(largura_mm, altura_mm)
    total = contar_paginas(caminho_pdf)
    if total < 1:
        raise PdfInvalido("o PDF não tem páginas")
    if total > max_paginas:
        raise PdfInvalido(f"o PDF tem {total} páginas; o limite configurado é {max_paginas}")
    imagens = []
    for pagina in range(1, total + 1):          # uma página por vez: pouca memória no Pi
        pronta = encaixar(renderizar_pagina(caminho_pdf, pagina), largura, altura)
        if pronta is not None:
            imagens.append(pronta)
    return imagens, total


def comando_tspl(img, largura_mm, altura_mm, gap_mm):
    """Monta o trabalho TSPL completo de UMA etiqueta (SIZE … BITMAP … PRINT)."""
    um_bit = img.convert("1", dither=Image.Dither.NONE)   # 1 = branco = não imprime
    bytes_por_linha = (um_bit.width + 7) // 8
    cabecalho = (f"SIZE {largura_mm} mm,{altura_mm} mm\r\n"
                 f"GAP {gap_mm} mm,0 mm\r\n"
                 "DIRECTION 1\r\n"
                 "CLS\r\n"
                 f"BITMAP 0,0,{bytes_por_linha},{um_bit.height},0,").encode("ascii")
    return cabecalho + um_bit.tobytes() + b"\r\nPRINT 1,1\r\n"


def imagem_teste(largura_mm, altura_mm):
    """Padrão de teste (borda, textos, faixas e diagonal), igual ao da bancada."""
    largura, altura = tamanho_pontos(largura_mm, altura_mm)
    img = Image.new("L", (largura, altura), 255)
    d = ImageDraw.Draw(img)

    def fonte(tam):
        try:
            return ImageFont.load_default(size=tam)
        except TypeError:                               # Pillow antigo
            return ImageFont.load_default()

    d.rectangle([4, 4, largura - 5, altura - 5], outline=0, width=6)
    d.text((60, 60), "TOPO - TESTE D400", fill=0, font=fonte(56))
    d.text((60, 160), "Add-on Impressora D400 (Home Assistant)", fill=0, font=fonte(36))
    y1, y2 = altura // 3, altura // 3 + altura // 4
    for x in range(0, largura, 40):
        d.rectangle([x, y1, x + 19, y2], fill=0)
    d.line([0, y2 + 50, largura, altura - 50], fill=0, width=8)
    d.text((60, altura - 150), "RODAPE", fill=0, font=fonte(56))
    return img
