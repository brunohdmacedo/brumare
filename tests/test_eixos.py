# SPDX-License-Identifier: GPL-3.0-or-later
"""Ajuste dos eixos, moldura, marcas e textos no gráfico (3.10.2)."""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import brumare as B


def test_parse_texto():
    assert B._parse_texto("50,90,↑ spin up", 14) == (50.0, 90.0, "↑ spin up", 14, "black")
    assert B._parse_texto("50,10,↓ spin down,18", 14) == (50.0, 10.0, "↓ spin down", 18.0, "black")
    assert B._parse_texto("10,20,a, b,12,#cc0000", 14) == (10.0, 20.0, "a, b", 12.0, "#cc0000")


def _fig(**aj):
    antigo = dict(B.AJ)
    B.AJ.update(aj)
    try:
        fig, ax = plt.subplots()
        ax.plot([0, 1], [0, 1]); ax.set_xlim(-2, 6); ax.set_ylim(0, 5)
        ax._aj_e = "x"; ax._aj_d = "y"
        B._ajusta_eixos(fig)
        B._ajusta_eixos(fig)             # salvar em vários formatos não duplica o texto
        return fig, ax
    finally:
        B.AJ.clear(); B.AJ.update(antigo)


def test_ajuste_eixos():
    fig, ax = _fig(passo_e=2.0, dmax=20.0, dmin=-5.0, passo_dos=5.0)
    assert ax.get_ylim() == (-5.0, 20.0)
    assert [float(t) for t in ax.get_xticks() if -2 <= t <= 6] == [-2.0, 0.0, 2.0, 4.0, 6.0]


def test_moldura_marcas_e_texto():
    fig, ax = _fig(moldura=3.0, aberta=True, marca_comp=9.0, tam_titulo=18, textos=[(50.0, 90.0, "↑ spin up", 16.0, "black")])
    assert ax.spines["left"].get_linewidth() == 3.0
    assert not ax.spines["top"].get_visible() and not ax.spines["right"].get_visible()
    assert ax.xaxis.get_major_ticks()[0].tick1line.get_markersize() == 9.0
    assert [t.get_text() for t in ax.texts] == ["↑ spin up"]


def test_numeros_por_eixo_ef_e_negrito():
    fig, ax = plt.subplots()
    ax.axhline(0); ax._ef_txt = ax.text(0.9, 0, "EF = 1.837 eV"); ax._aj_e = "y"
    antigo = dict(B.AJ)
    B.AJ.update(tam_x=18.0, tam_y=30.0, tam_ef=22.0, pos_ef=(40.0, 60.0), fonte_ef="serif")
    try:
        B._ajusta_eixos(fig)
    finally:
        B.AJ.clear(); B.AJ.update(antigo)
    assert ax.xaxis.get_majorticklabels()[0].get_fontsize() == 18.0
    assert ax.yaxis.get_majorticklabels()[0].get_fontsize() == 30.0
    assert ax._ef_txt.get_fontsize() == 22.0 and ax._ef_txt.get_position() == (0.4, 0.6)
    assert ax._ef_txt.get_fontfamily() == ["serif"]
    assert ax._ef_txt.get_text() == "EF = 1.837 eV"                # o valor não muda
