"""Cores de elementos e orbitais (3.10.0): iguais as da estrutura 3D (VESTA) e identicas no JavaScript e no Python."""
import json
import os
import re
import shutil
import subprocess
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import brumare as bm  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CASOS = [("Mg", "s", 0, 1, 0.18), ("Mg", "p", 0, 1, 0.18), ("Fe", "d", 0, 5, 0.26), ("Fe", "d", 4, 5, 0.26),
         ("O", "f", 1, 3, 0.16), ("H", "s", 0, 1, 0.18), ("Cu", "d", 1, 2, 0.24), ("C", "p", 0, 1, 0.18), ("Zz", "p", 0, 1, 0.18)]


def test_elemento_usa_a_cor_do_vesta():
    # elementos com luminosidade ja entre 0,34 e 0,56 ficam exatamente com a cor do VESTA
    for el in ("Mg", "O", "Cu", "Fe", "Si"):
        assert bm.cor_elemento(el) == bm.VESTA_COLORS[el].upper()


def test_orbitais_sao_tons_do_elemento_do_mais_claro_ao_mais_escuro():
    def lum(c):
        return bm._hex2hsl(c)[2]
    for el in ("Mg", "Fe", "O", "Cu"):
        ls = [lum(bm.cor_orbital(el, o)) for o in "spdf"]
        assert ls == sorted(ls, reverse=True), (el, ls)      # s mais claro, f mais escuro
        assert len(set(bm.cor_orbital(el, o) for o in "spdf")) == 4


def test_gama_dentro_do_orbital_distingue_as_componentes_m():
    cs = [bm.cor_orbital("Fe", "d", k, 5, 0.26) for k in range(5)]
    assert len(set(cs)) == 5


def test_elementos_diferentes_dao_cores_diferentes_no_mesmo_orbital():
    assert bm.cor_orbital("Mg", "p") != bm.cor_orbital("O", "p")


@pytest.mark.skipif(shutil.which("node") is None, reason="precisa do Node")
def test_javascript_igual_ao_python(tmp_path):
    html = open(os.path.join(RAIZ, "index.html"), encoding="utf-8").read()
    vesta = re.search(r"^const VESTA_COL = \{.*?\};$", html, re.M).group(0)
    ini = html.index("function _hex2hsl")
    fim = html.index("\n", html.index("return _hsl2hex(h + t[1]"))
    corpo = html[ini:fim]
    casos = json.dumps(CASOS)
    js = f"{vesta}\n{corpo}\nconst C = {casos};\nconsole.log(JSON.stringify(C.map(c => [elCor(c[0]), orbCor(...c)])));"
    f = tmp_path / "cores.js"
    f.write_text(js, encoding="utf-8")
    r = subprocess.run(["node", str(f)], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    esperado = [[bm.cor_elemento(c[0]), bm.cor_orbital(*c)] for c in CASOS]
    assert json.loads(r.stdout) == esperado
