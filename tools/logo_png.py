#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Gera os PNG/ICO da logo atual do BrUMaRe a partir dos SVG de assets/ (a logo plana: polvo, linha de Fermi e nome em curvas)
e copia a logo clara para os documentos (capa dos PDFs, teoria, manual). Uma só logo em todo lugar.
    python3 tools/logo_png.py        (pip install playwright; CHROMIUM=caminho do Chrome, se preciso)"""
import base64, os
from PIL import Image
from playwright.sync_api import sync_playwright

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(RAIZ, "assets")
ler = lambda n: open(os.path.join(A, n), encoding="utf-8").read()


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM") or None); pg = b.new_page()

        def uri(svg):
            return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode()

        def png(svg, w, h, saida, fundo=True):
            pg.set_viewport_size({"width": w, "height": h})
            pg.set_content(f'<body style="margin:0;background:{"#fff" if fundo else "transparent"}"><img src="{uri(svg)}" width="{w}" height="{h}" style="display:block">')
            pg.wait_for_timeout(100)
            pg.screenshot(path=saida, omit_background=not fundo)

        marca = ler("brumare-mark.svg")
        for t in (64, 128, 256, 512, 1024):
            png(marca, t, t, os.path.join(A, f"brumare-{t}.png"), fundo=False)
        png(ler("brumare-logo-claro.svg"), 1984, 608, os.path.join(A, "brumare-logo-claro.png"))
        png(ler("brumare-logo-vertical-claro.svg"), 1456, 952, os.path.join(A, "brumare-logo-vertical-claro.png"))
        # imagem de compartilhamento 1200x630: a logo escura sobre o mesmo fundo, com a descrição
        esc = ler("brumare-logo-escuro.svg").replace('width="992" height="304"', 'width="1000" height="306"', 1)
        pg.set_viewport_size({"width": 1200, "height": 630})
        pg.set_content('<style>@font-face{font-family:JB;src:url(file://' + os.path.join(RAIZ, "vendor/fonts/JetBrainsMono.woff2") + ')}'
                       'body{margin:0;width:1200px;height:630px;background:#070C0B;color:#7FD9C4;font:26px JB,monospace;position:relative}'
                       '.l{position:absolute;left:100px;top:110px}.t{position:absolute;left:100px;top:440px;font-size:25px}.u{position:absolute;left:100px;top:540px;color:#4FE3C1;font-size:26px}</style>'
                       f'<div class="l"><img src="{uri(esc)}" width="1000" height="306" style="display:block"></div><div class="t">CASTEP · VASP · SIESTA · Quantum ESPRESSO · ORCA · e mais 16 programas</div><div class="u">brunohdmacedo.tech/brumare</div>')
        pg.wait_for_timeout(300); pg.screenshot(path=os.path.join(A, "brumare-og.png"))
        b.close()
    Image.open(os.path.join(A, "brumare-256.png")).save(os.path.join(A, "brumare.ico"), sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    claro = Image.open(os.path.join(A, "brumare-logo-claro.png"))
    for d in ("docs/img/brumare-logo-claro.png", "docs/manual/img/brumare-logo-claro.png", "docs/teoria/logo.png"):
        claro.save(os.path.join(RAIZ, d))
    Image.open(os.path.join(A, "brumare-256.png")).save(os.path.join(RAIZ, "docs/manual/img/brumare-256.png"))
    print("logos geradas em assets/ e copiadas para docs/")


if __name__ == "__main__":
    main()
