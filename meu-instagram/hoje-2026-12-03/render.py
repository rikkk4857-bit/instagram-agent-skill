#!/usr/bin/env python3
"""
Desenha o carrossel (1080x1350) e os stories (1080x1920) de hoje
nas cores da marca: roxo, preto e branco.

    pip install pillow
    python3 render.py                      # sem @ nos slides
    python3 render.py --handle @oteuperfil # com o @ no canto de cada slide

Fonte: Montserrat (SIL Open Font License), na pasta fontes/.
"""

import argparse
import os

from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
FONTES = os.path.join(AQUI, "fontes")
SAIDA = os.path.join(AQUI, "imagens")

# Paleta da marca
PRETO = (10, 10, 15)
BRANCO = (255, 255, 255)
ROXO = (124, 58, 237)        # #7C3AED  cor principal
ROXO_CLARO = (167, 139, 250)  # #A78BFA  só para detalhes em fundo preto
CINZA_TEXTO = (212, 212, 220)  # texto corrido em fundo preto
PRETO_SUAVE = (60, 60, 70)     # texto corrido em fundo branco

W, H = 1080, 1350
MARGEM = 120  # fora disto o recorte da grelha pode cortar


def fonte(peso, tamanho):
    return ImageFont.truetype(os.path.join(FONTES, f"m{peso}.ttf"), tamanho)


def quebrar(draw, texto, f, largura):
    linhas, atual = [], ""
    for palavra in texto.split():
        teste = (atual + " " + palavra).strip()
        if draw.textlength(teste, font=f) <= largura:
            atual = teste
        else:
            linhas.append(atual)
            atual = palavra
    if atual:
        linhas.append(atual)
    return linhas


def bloco(draw, xy, texto, f, cor, largura, entrelinha=1.18):
    x, y = xy
    for linha in quebrar(draw, texto, f, largura):
        draw.text((x, y), linha, font=f, fill=cor)
        y += int(f.size * entrelinha)
    return y


def seta(draw, x, y, cor, comp=70, esp=8):
    draw.line([(x, y), (x + comp, y)], fill=cor, width=esp)
    draw.polygon([(x + comp + 18, y), (x + comp - 8, y - 20), (x + comp - 8, y + 20)], fill=cor)


def visto(draw, x, y, cor, t=34, esp=9):
    draw.line([(x, y + t * 0.55), (x + t * 0.38, y + t * 0.9), (x + t, y + t * 0.1)],
              fill=cor, width=esp, joint="curve")


def rodape(draw, n, total, handle, cor_txt, cor_marca):
    f = fonte(600, 30)
    draw.rectangle([MARGEM, H - 95, MARGEM + 22, H - 73], fill=cor_marca)
    if handle:
        draw.text((MARGEM + 40, H - 102), handle, font=f, fill=cor_txt)
    contador = f"{n}/{total}"
    draw.text((W - MARGEM - draw.textlength(contador, font=f), H - 102), contador,
              font=f, fill=cor_txt)


def destaque(draw, x, y, texto, f, cor_fundo, cor_txt, pad=(18, 6)):
    l = draw.textlength(texto, font=f)
    a = f.getbbox("Ag")
    draw.rectangle([x - pad[0], y + a[1] - pad[1], x + l + pad[0], y + a[3] + pad[1] + 4],
                   fill=cor_fundo)
    draw.text((x, y), texto, font=f, fill=cor_txt)
    return l


# ---------------------------------------------------------------- carrossel

PONTOS = [
    ("Abre em menos de 3 segundos?",
     "Desliga o Wi-Fi e abre o site no telemóvel. Conta. Se chegares aos 3, o cliente já saiu."),
    ("Ligas com um toque?",
     "O telefone ou o WhatsApp tem de estar à vista sem fazer scroll. E tem de dar para carregar."),
    ("Lês sem fazer zoom?",
     "Se tens de abrir os dedos para ler o horário, o site não foi feito para telemóvel."),
    ("Sabes quanto custa?",
     "Nem que seja \"a partir de\". Sem preço à vista, o cliente vai perguntar a outro."),
    ("Apareces no Google?",
     "Pesquisa o nome do teu negócio e a tua cidade. Se o primeiro resultado não és tu, é outro."),
]
RESUMO = ["Abre em menos de 3 s", "Liga-se com um toque", "Lê-se sem zoom",
          "Tem o preço à vista", "Aparece no Google"]
TOTAL = 2 + len(PONTOS) + 2


def capa(handle):
    img = Image.new("RGB", (W, H), PRETO)
    d = ImageDraw.Draw(img)
    # etiqueta
    fe = fonte(800, 30)
    d.rounded_rectangle([MARGEM, 190, MARGEM + d.textlength("TESTE RÁPIDO", font=fe) + 48, 250],
                        radius=30, fill=ROXO)
    d.text((MARGEM + 24, 200), "TESTE RÁPIDO", font=fe, fill=BRANCO)
    # título
    ft = fonte(900, 116)
    y = 330
    d.text((MARGEM, y), "O teste", font=ft, fill=BRANCO)
    y += 132
    d.text((MARGEM, y), "dos", font=ft, fill=BRANCO)
    y += 150
    destaque(d, MARGEM + 18, y, "60 segundos", ft, ROXO, BRANCO, pad=(18, 4))
    y += 190
    bloco(d, (MARGEM, y), "Faz isto ao teu site antes que um cliente o faça.",
          fonte(600, 44), CINZA_TEXTO, W - 2 * MARGEM)
    # desliza
    fd = fonte(800, 32)
    d.text((MARGEM, H - 230), "DESLIZA", font=fd, fill=ROXO_CLARO)
    seta(d, MARGEM + d.textlength("DESLIZA", font=fd) + 24, H - 210, ROXO_CLARO)
    rodape(d, 1, TOTAL, handle, CINZA_TEXTO, ROXO)
    return img


def risco(handle):
    img = Image.new("RGB", (W, H), ROXO)
    d = ImageDraw.Draw(img)
    y = bloco(d, (MARGEM, 340), "O teu cliente faz este teste sem saber.",
              fonte(900, 84), BRANCO, W - 2 * MARGEM, 1.15)
    y += 50
    bloco(d, (MARGEM, y), "Se o site falha, ele volta ao Google e marca no vizinho.",
          fonte(600, 48), BRANCO, W - 2 * MARGEM, 1.3)
    rodape(d, 2, TOTAL, handle, BRANCO, PRETO)
    return img


def ponto(i, titulo, texto, handle):
    img = Image.new("RGB", (W, H), PRETO)
    d = ImageDraw.Draw(img)
    fn = fonte(900, 300)
    d.text((MARGEM - 12, 150), f"0{i}", font=fn, fill=ROXO)
    y = bloco(d, (MARGEM, 560), titulo, fonte(800, 78), BRANCO, W - 2 * MARGEM, 1.15)
    d.rectangle([MARGEM, y + 30, MARGEM + 110, y + 40], fill=ROXO)
    bloco(d, (MARGEM, y + 85), texto, fonte(400, 44), CINZA_TEXTO, W - 2 * MARGEM, 1.4)
    rodape(d, i + 2, TOTAL, handle, CINZA_TEXTO, ROXO)
    return img


def resumo(handle):
    img = Image.new("RGB", (W, H), BRANCO)
    d = ImageDraw.Draw(img)
    d.text((MARGEM, 170), "GUARDA ISTO", font=fonte(800, 32), fill=ROXO)
    bloco(d, (MARGEM, 225), "O teste dos 60 segundos", fonte(900, 72), PRETO, W - 2 * MARGEM, 1.12)
    y = 470
    fi = fonte(800, 50)
    for item in RESUMO:
        d.rounded_rectangle([MARGEM, y, MARGEM + 74, y + 74], radius=16, fill=ROXO)
        visto(d, MARGEM + 19, y + 18, BRANCO)
        d.text((MARGEM + 110, y + 8), item, font=fi, fill=PRETO)
        y += 120
    bloco(d, (MARGEM, y + 30), "Falhou um? É um cliente a ir para outro.",
          fonte(600, 38), PRETO_SUAVE, W - 2 * MARGEM)
    rodape(d, TOTAL - 1, TOTAL, handle, PRETO_SUAVE, ROXO)
    return img


def cta(handle):
    img = Image.new("RGB", (W, H), ROXO)
    d = ImageDraw.Draw(img)
    fg = fonte(900, 104)
    d.text((MARGEM, 380), "Comenta", font=fg, fill=BRANCO)
    l = d.textlength("TESTE", font=fg)
    d.rounded_rectangle([MARGEM - 10, 520, MARGEM + l + 50, 670], radius=26, fill=PRETO)
    d.text((MARGEM + 20, 530), "TESTE", font=fg, fill=BRANCO)
    bloco(d, (MARGEM, 760), "Eu faço o teste ao teu site e mando-te o resultado por mensagem.",
          fonte(600, 48), BRANCO, W - 2 * MARGEM, 1.3)
    rodape(d, TOTAL, TOTAL, handle, BRANCO, PRETO)
    return img


# ---------------------------------------------------------------- stories

SW, SH = 1080, 1920
# zona segura dos stories: deixar ~250 px em cima e ~340 px em baixo livres


def story_sondagem():
    img = Image.new("RGB", (SW, SH), PRETO)
    d = ImageDraw.Draw(img)
    d.text((MARGEM, 330), "PERGUNTA RÁPIDA", font=fonte(800, 34), fill=ROXO_CLARO)
    bloco(d, (MARGEM, 400), "Quanto demora o teu site a abrir no telemóvel?",
          fonte(900, 92), BRANCO, SW - 2 * MARGEM, 1.15)
    # espaço para o sticker de sondagem (y ~ 1000 a 1350)
    d.rectangle([MARGEM, 1480, MARGEM + 110, 1490], fill=ROXO)
    d.text((MARGEM, 1515), "Responde. Amanhã mostro como medir.", font=fonte(600, 38),
           fill=CINZA_TEXTO)
    return img


def story_post():
    img = Image.new("RGB", (SW, SH), ROXO)
    d = ImageDraw.Draw(img)
    bloco(d, (MARGEM, 330), "5 pontos. 60 segundos.", fonte(900, 96), BRANCO, SW - 2 * MARGEM, 1.12)
    d.text((MARGEM, 600), "O teste completo está no feed.", font=fonte(600, 44), fill=BRANCO)
    # espaço para partilhar o post do carrossel (y ~ 760 a 1450)
    fd = fonte(800, 34)
    d.text((MARGEM, 1530), "TOCA NO POST", font=fd, fill=BRANCO)
    seta(d, MARGEM + d.textlength("TOCA NO POST", font=fd) + 24, 1550, BRANCO)
    return img


def story_pergunta():
    img = Image.new("RGB", (SW, SH), BRANCO)
    d = ImageDraw.Draw(img)
    d.text((MARGEM, 330), "DE GRAÇA, SÓ HOJE", font=fonte(800, 34), fill=ROXO)
    bloco(d, (MARGEM, 400), "Manda-me o link do teu site.", fonte(900, 92), PRETO,
          SW - 2 * MARGEM, 1.15)
    bloco(d, (MARGEM, 640), "Eu digo-te qual dos 5 pontos falha.", fonte(600, 46),
          PRETO_SUAVE, SW - 2 * MARGEM, 1.3)
    # espaço para a caixa de perguntas (y ~ 900 a 1350)
    d.rectangle([MARGEM, 1500, SW - MARGEM, 1508], fill=ROXO)
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--handle", default="", help="o teu @, aparece no canto de cada slide")
    a = ap.parse_args()
    os.makedirs(SAIDA, exist_ok=True)

    slides = [capa(a.handle), risco(a.handle)]
    slides += [ponto(i, t, x, a.handle) for i, (t, x) in enumerate(PONTOS, 1)]
    slides += [resumo(a.handle), cta(a.handle)]
    for n, s in enumerate(slides, 1):
        s.save(os.path.join(SAIDA, f"carrossel-{n:02d}.png"), optimize=True)

    for nome, s in [("story-1-sondagem", story_sondagem()),
                    ("story-2-post", story_post()),
                    ("story-3-pergunta", story_pergunta())]:
        s.save(os.path.join(SAIDA, f"{nome}.png"), optimize=True)
    print(f"{len(slides)} slides + 3 stories em {SAIDA}")


if __name__ == "__main__":
    main()
