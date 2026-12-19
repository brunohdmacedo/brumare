"""3.4.4: projeções do projwfc.x do Quantum ESPRESSO (PDOS e bandas com peso). Arquivos do aiida-quantumespresso
(MIT; ver tests/data/ORIGEM.md). Referência: o |psi|^2 que o próprio projwfc.x escreve para cada estado."""
import contextlib, io, json, os, re, shutil, subprocess, sys
import numpy as np
import pytest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
import brumare as bm  # noqa: E402

D = os.path.join(RAIZ, "tests", "data", "programas", "qe_projwfc")
CASOS = ["nonpolarised", "spinpolarised", "noncollinear"]


def _psi2(fn):
    return [float(x) for x in re.findall(r"\|psi\|\^2 = ([\d.]+)", open(fn, encoding="utf-8").read())]


@pytest.mark.parametrize("caso", CASOS)
def test_pesos_somam_psi2(caso):
    R = bm.read_projwfc_out(os.path.join(D, caso, "aiida.out"))
    soma = R["w"].sum(axis=2).ravel()
    ref = np.array(_psi2(os.path.join(D, caso, "aiida.out")))
    assert len(ref) == len(soma)
    assert np.allclose(soma, ref, atol=0.02)          # o projwfc.x omite componentes muito pequenas (< 0,001)


@pytest.mark.parametrize("caso,nest,ns", [("nonpolarised", 8, 1), ("spinpolarised", 26, 2), ("noncollinear", 52, 1)])
def test_qe_ganha_pdos_e_bandas_com_peso(caso, nest, ns, tmp_path):
    bm._VIRT.clear()
    with contextlib.redirect_stdout(io.StringIO()):
        seed = bm.load_qe(os.path.join(D, caso))
    P = bm._VIRT[seed + ".pdos_bin"]
    B = bm._VIRT[seed + ".bands"]
    assert P["w"].shape == (ns, B["hdr"]["nk"], B["hdr"]["neig"][0], nest)
    with contextlib.redirect_stdout(io.StringIO()):
        bm.main(["--quiet", os.path.join(D, caso), "--outdir", str(tmp_path), "--dpi", "40"])
    nomes = os.listdir(tmp_path)
    assert any("pdos" in n for n in nomes) and any("fatbands" in n for n in nomes)


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js nao instalado")
def test_pagina_le_o_mesmo_projwfc(tmp_path):
    H = open(os.path.join(RAIZ, "index.html"), encoding="utf-8").read()
    i = H.index("/* 3.4.4: projwfc.x do Quantum ESPRESSO")
    js = H[i:H.index("function qeToSeed(D, R){", i)]
    js += "\nconst fs = require('fs'); const out = {};\nfor (const f of process.argv.slice(2)){ const P = parseProjwfc(fs.readFileSync(f, 'utf8')); out[f] = {est: P.estados, soma: P.w.flat(2).reduce((a, b) => a + b, 0), n: P.w.length}; }\nconsole.log(JSON.stringify(out));\n"
    f = tmp_path / "p.js"; f.write_text(js, encoding="utf-8")
    arqs = [os.path.join(D, c, "aiida.out") for c in CASOS]
    r = subprocess.run(["node", str(f)] + arqs, capture_output=True, text=True, encoding="utf-8", timeout=120)
    assert r.returncode == 0, r.stderr
    W = json.loads(r.stdout)
    for a in arqs:
        P = bm.read_projwfc_out(a)
        assert W[a]["n"] == P["w"].shape[0] and W[a]["soma"] == pytest.approx(float(P["w"].sum()), rel=1e-9)
        assert [tuple(e) for e in W[a]["est"]] == [tuple(e) for e in P["estados"]]



def test_fatbands_layout_unico_python(tmp_path):
    """--fat-layout ambos gera os painéis separados e a figura única combinada."""
    bm._VIRT.clear()
    with contextlib.redirect_stdout(io.StringIO()):
        bm.main(["--quiet", os.path.join(D, "nonpolarised"), "--outdir", str(tmp_path),
                 "--dpi", "40", "--no-defect", "--fat-layout", "ambos"])
    nomes = os.listdir(tmp_path)
    assert any("fatbands.png" in n for n in nomes), nomes
    assert any("fatbands_unico.png" in n for n in nomes), nomes


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js nao instalado")
def test_editor_em_controles_e_fatw_unico(tmp_path):
    """Editor de gráficos integrado em Controles, controles de fatw e sintaxe JS válida."""
    H = open(os.path.join(RAIZ, "index.html"), encoding="utf-8").read()
    aside = re.search(r"<aside\b[^>]*id=\"side\"[^>]*>(.*?)</aside>", H, flags=re.S)
    assert aside is not None
    assert 'id="editor"' in aside.group(1)
    for tok in ('id="fatBar"', 'id="inFatOp"', 'id="chkFatBase"', 'BAND_BASE', 'baseBandCurve'):
        assert tok in H, tok
    for idx, sc in enumerate(re.findall(r"<script(?:\s[^>]*)?>(.*?)</script>", H, flags=re.S)):
        if not sc.strip():
            continue
        p = tmp_path / f"sc_{idx}.js"; p.write_text(sc, encoding="utf-8")
        r = subprocess.run(["node", "--check", str(p)], capture_output=True, text=True, encoding="utf-8", timeout=60)
        assert r.returncode == 0, f"script #{idx}: {r.stderr}"
