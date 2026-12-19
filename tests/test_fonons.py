"""3.2.0: fônons. Referências: o thermal_properties.yaml do próprio phonopy e os valores escritos nos .phonon do CASTEP
(origem dos arquivos em tests/data/fonons/ORIGEM.md). A página (JavaScript, no Node) tem de ler os mesmos números."""
import json
import os
import re
import shutil
import subprocess
import sys

import numpy as np
import pytest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
import brumare as bm  # noqa: E402

D = os.path.join(RAIZ, "tests", "data", "fonons")


def _ref_phonopy():
    T, F, S, C = [], [], [], []
    txt = open(os.path.join(D, "phonopy_NaCl", "thermal_properties.yaml"), encoding="utf-8").read()
    zpe = float(re.search(r"zero_point_energy:\s*([-\d.]+)", txt).group(1))
    for m in re.finditer(r"temperature:\s*([-\d.]+)\s*\n\s*free_energy:\s*([-\d.]+)\s*\n\s*entropy:\s*([-\d.]+)\s*\n\s*heat_capacity:\s*([-\d.]+)", txt):
        T.append(float(m.group(1))); F.append(float(m.group(2))); S.append(float(m.group(3))); C.append(float(m.group(4)))
    return zpe, np.array(T), np.array(F), np.array(S), np.array(C)


def test_phonopy_termodinamica_igual_ao_phonopy():
    M = bm.ler_fonons(os.path.join(D, "phonopy_NaCl", "mesh.yaml"))
    assert M["tipo"] == "malha" and M["freq"].shape[1] == 6 and abs(M["w"].sum() - 1) < 1e-12
    zpe, T, F, S, C = _ref_phonopy()
    assert len(T) > 50
    R = bm.fon_termo(M["freq"], M["w"], T)
    assert R["zpe_kjmol"] == pytest.approx(zpe, abs=2e-4)
    assert np.allclose(R["F"], F, atol=2e-3) and np.allclose(R["S"], S, atol=2e-3) and np.allclose(R["Cv"], C, atol=2e-3)


def test_phonopy_caminho_rotulos():
    B = bm.ler_fonons(os.path.join(D, "phonopy_NaCl", "band.yaml"))
    assert B["tipo"] == "caminho" and len(B["q"]) == 164
    assert B["labels"] == ["\u0393", "X", "M", "\u0393", "R"]
    assert not bm.fon_modos_imag(B)


def test_castep_le_o_que_o_programa_escreveu():
    F = bm.ler_fonons(os.path.join(D, "castep", "NaH.phonon"))
    assert list(F["freq"][0][:3]) == pytest.approx([91.847109, 91.847109, 166.053018])
    assert [a["el"] for a in F["atomos"]] == ["H", "Na"] and F["tipo"] == "malha"
    G = bm.ler_fonons(os.path.join(D, "castep", "Si2-sc-skew-666-grid.phonon"))
    assert G["tipo"] == "malha"                      # pesos diferentes: malha reduzida, não caminho
    assert len(bm.fon_modos_imag(G)) == 5            # frequências negativas escritas no arquivo


def test_castep_iv_e_lo_to():
    F = bm.ler_fonons(os.path.join(D, "castep", "Na2SO4.phonon"))
    assert len(F["q"]) == 1                          # Γ repetido com direções (LO-TO): fica a primeira
    E = bm.fon_espectro(F, "ir", 10.0)
    assert len(E["modos"]) == 15 and max(E["modos"], key=lambda m: m[2])[1] == pytest.approx(1231.42, abs=0.01)
    M = bm.fon_espectro(bm.ler_fonons(os.path.join(D, "castep", "MgO.phonon")), "ir")
    assert [round(m[1], 3) for m in M["modos"]] == [388.282] * 3 and M["modos"][0][2] == pytest.approx(9.2907251)


def test_cli_gera_saidas(tmp_path):
    bm.main(["--quiet", "--fonons", os.path.join(D, "phonopy_NaCl", "band.yaml") + "," + os.path.join(D, "phonopy_NaCl", "mesh.yaml"),
             "--outdir", str(tmp_path), "--dpi", "60"])
    for n in ("band_dispersao.dat", "band_dos.dat", "band_termo.dat", "band_fonons.txt", "band_fonons.png", "band_citacao.bib"):
        assert (tmp_path / n).is_file(), n
    g = np.loadtxt(tmp_path / "band_dos.dat")
    assert float(np.sum(0.5 * (g[1:, 1] + g[:-1, 1]) * np.diff(g[:, 0]))) == pytest.approx(6.0, rel=2e-3)   # integra 3N modos
    assert "togo2015phonopy" in (tmp_path / "band_citacao.bib").read_text(encoding="utf-8")


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js nao instalado")
def test_pagina_le_os_mesmos_fonons(tmp_path):
    H = open(os.path.join(RAIZ, "index.html"), encoding="utf-8").read()
    js = H[H.index("/* <fonons>"):H.index("/* </fonons> */")]
    js += r"""
const fs = require('fs'), out = {};
for (const fn of process.argv.slice(2)){ const t = fs.readFileSync(fn, 'utf8'), nome = fn.split(/[\\/]/).pop();
  const F = /\.phonon$/.test(fn) ? fonLerCastep(t, nome) : fonLerYaml(t, nome);
  fonTipo(F, () => true, null);
  let soma = 0; for (const f of F.freq) for (const x of f) soma += x;
  const R = fonTermo(F.freq, F.w, [0, 300, 1000]), E = fonEspectro(F, 'ir', 10), G = fonDOS(F.freq, F.w, 5);
  out[nome] = {nq: F.q.length, soma, zpe: R.zpe, F: R.F, S: R.S, Cv: R.Cv, ir: E ? E.modos : null, imag: fonImag(F).length, dosN: G.eg.length, dosSoma: G.g.reduce((a, b) => a + b, 0)}; }
console.log(JSON.stringify(out));
"""
    f = tmp_path / "fon.js"
    f.write_text(js, encoding="utf-8")
    arqs = [os.path.join(D, "phonopy_NaCl", "mesh.yaml"), os.path.join(D, "castep", "Na2SO4.phonon"), os.path.join(D, "castep", "Si2-sc-skew-666-grid.phonon")]
    r = subprocess.run(["node", str(f)] + arqs, capture_output=True, text=True, encoding="utf-8", timeout=300)
    assert r.returncode == 0, r.stderr
    W = json.loads(r.stdout)
    for fn in arqs:
        P = bm.ler_fonons(fn)
        w = W[os.path.basename(fn)]
        assert w["nq"] == len(P["q"]) and w["soma"] == pytest.approx(float(P["freq"].sum()), rel=1e-12)
        R = bm.fon_termo(P["freq"], P["w"], [0, 300, 1000])
        assert w["zpe"] == pytest.approx(R["zpe"], rel=1e-12)
        for k in ("F", "S", "Cv"):
            assert w[k] == pytest.approx(list(R[k]), rel=1e-10, abs=1e-10)
        assert w["imag"] == len(bm.fon_modos_imag(P))
        sig = 5.0
        eg = np.arange(min(0.0, float(np.nanmin(P["freq"]))) - 3 * sig, float(np.nanmax(P["freq"])) * 1.08 + 3 * sig, max(sig / 5, 0.2))
        g = bm.gaussian_dos(P["freq"], P["w"], None, eg, sig)[0]
        assert w["dosN"] == len(eg) and w["dosSoma"] == pytest.approx(float(g.sum()), rel=1e-6)
        E = bm.fon_espectro(P, "ir", 10.0)
        if E:
            assert [m[0] for m in w["ir"]] == [m[0] for m in E["modos"]]


# ---------------------------------------------------------------- 3.3.0: outros programas
M = os.path.join(D, "moleculas")


@pytest.mark.parametrize("rel,prog,n,zpe_ref", [
    ("gaussian16_dvb_raman.out", "Gaussian", 54, 0.177131),        # "Zero-point correction= 0.177131 (Hartree/Particle)"
    ("orca6_dvb_raman.out", "ORCA", 60, 0.17649693),              # "Zero point energy ... 0.17649693 Eh"
    ("xtb_dvb/vibspectrum", "xtb", 60, 0.161236858990),           # xtb: ":: zero point energy 0.161236858990 Eh ::"
    ("nwchem7_dvb_ir.out", "NWChem", 60, None),                   # o NWChem imprime a ZPE das frequências não projetadas
    ("psi4_dvb_ir_rhf.out", "Psi4", 54, None)])
def test_moleculas_frequencias_e_zpe(rel, prog, n, zpe_ref):
    F = bm.ler_fonons(os.path.join(M, rel))
    assert F["programa"] == prog and F["molecula"] and F["freq"].shape == (1, n)
    assert not bm.fon_modos_imag(F)
    if zpe_ref is not None:
        R = bm.fon_termo(F["freq"], F["w"], [298.15])
        assert R["zpe"] / bm.HA2EV == pytest.approx(zpe_ref, abs=2e-6)


def test_gaussian_entropia_e_cv_vibracionais():
    F = bm.ler_fonons(os.path.join(M, "gaussian16_dvb_raman.out"))
    R = bm.fon_termo(F["freq"], F["w"], [298.15])
    cal = 4.184
    assert R["S"][0] / cal == pytest.approx(23.144, abs=0.01) and R["Cv"][0] / cal == pytest.approx(27.594, abs=0.01)
    assert F["raman"] is not None and F["ir"][0][0] == pytest.approx(0.0340)


def test_orca_tabelas_iv_e_raman_separadas():
    F = bm.ler_fonons(os.path.join(M, "orca6_dvb_raman.out"))
    assert F["ir"][0][6] == pytest.approx(0.02) and F["raman"][0][7] == pytest.approx(2.788888)


def test_qe_matdyn_caminho_dos_e_rotulos():
    F = bm.ler_fonons(os.path.join(D, "qe_AlAs", "alas.freq"))
    assert F["tipo"] == "caminho" and F["freq"].shape == (161, 6) and F["labels"] == ["\u0393", "X", "X", "\u0393", "L"]
    assert list(F["freq"][0][3:]) == pytest.approx([375.5172, 375.5172, 410.5598])
    G = bm.ler_fonons(os.path.join(D, "qe_AlAs", "alas.phdos"))
    x, g = G["dos_prog"]
    assert float(np.sum(0.5 * (g[1:] + g[:-1]) * np.diff(x))) == pytest.approx(6.0, abs=0.02)


def test_vasp_dfpt_gama():
    F = bm.ler_fonons(os.path.join(D, "vasp", "vasprun.xml"))
    assert bm.tipo_fonon(os.path.join(D, "vasp", "vasprun.xml")) == "+vasp"
    assert F["freq"].shape == (1, 48) and len(F["atomos"]) == 16
    # maior autovalor da matriz dinâmica: -0.928984255 eV/(Å² amu) -> sqrt * 15.633302 THz
    assert F["freq"][0][-1] == pytest.approx(np.sqrt(0.928984255) * 15.633302 * bm.THZ_CM1, rel=1e-6)


def test_siesta_vibra_e_anaddb():
    S = bm.ler_fonons(os.path.join(D, "siesta_Hchain", "h_chain_vibra.bands"))
    assert S["tipo"] == "caminho" and S["labels"] == ["\u0393", "X", "\u0393"] and S["freq"][0][0] == pytest.approx(-850.0478)
    A = bm.ler_fonons(os.path.join(D, "abinit", "trf2_5.abo"))
    assert A["freq"].shape == (151, 6) and A["labels"][:3] == ["\u0393", "X", "\u0393"]
    assert A["loto"][0][1][-1] == pytest.approx(379.8161)          # LO em Γ na direção (1,0,0)
    assert A["freq"][0][-1] == pytest.approx(344.2594)              # TO em Γ


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js nao instalado")
def test_pagina_le_os_outros_programas(tmp_path):
    H = open(os.path.join(RAIZ, "index.html"), encoding="utf-8").read()
    js = H[H.index("/* <fonons>"):H.index("/* </fonons> */")]
    js += r"""
const fs = require('fs'), path = require('path'), out = {};
for (const fn of process.argv.slice(2)){ const t = fs.readFileSync(fn, 'utf8'), nome = path.basename(fn), dir = path.dirname(fn), nomes = fs.readdirSync(dir);
  const tp = fonTipoArquivo(nome, t, nomes), k = (tp || '').replace('+', '');
  const outros = nomes.filter(n => n !== nome && fs.statSync(path.join(dir, n)).isFile()).map(n => fs.readFileSync(path.join(dir, n), 'latin1'));
  const F = k === 'gaussian' ? fonLerGaussian(t, nome) : k === 'orca' ? fonLerOrca(t, nome) : k === 'nwchem' ? fonLerNwchem(t, nome) : k === 'psi4' ? fonLerPsi4(t, nome)
    : k === 'vibspectrum' ? fonLerVibspectrum(t, nome, nomes) : k === 'qe_freq' ? fonLerQeFreq(t, nome, fonQeRede(outros)) : k === 'qe_dos' ? fonLerQeDos(t, nome)
    : k === 'vasp' ? fonLerVaspDynmat(t, nome) : k === 'siesta' ? fonLerSiestaBands(t, nome, fs.readFileSync(fn.slice(0, -6) + '.vectors', 'utf8')) : fonLerAnaddb(t, nome);
  fonRotular(F);
  let soma = 0; for (const f of F.freq) for (const x of f) soma += x;
  const R = F.freq.length ? fonTermo(F.freq, F.w, [298.15]) : null;
  out[nome] = {tp, prog: F.programa, nq: F.q.length, soma, zpe: R ? R.zpe : null, labels: F.labels || null, ir: F.ir ? F.ir[0].reduce((a, b) => a + b, 0) : null,
    raman: F.raman ? F.raman[0].reduce((a, b) => a + b, 0) : null, loto: F.loto || null, dos: F.dos_prog ? F.dos_prog[1].reduce((a, b) => a + b, 0) : null}; }
console.log(JSON.stringify(out));
"""
    f = tmp_path / "fon2.js"
    f.write_text(js, encoding="utf-8")
    arqs = [os.path.join(M, x) for x in ("gaussian16_dvb_raman.out", "orca6_dvb_raman.out", "nwchem7_dvb_ir.out", "psi4_dvb_ir_rhf.out", "xtb_dvb/vibspectrum")] + \
        [os.path.join(D, "qe_AlAs", "alas.freq"), os.path.join(D, "qe_AlAs", "alas.phdos"), os.path.join(D, "vasp", "vasprun.xml"),
         os.path.join(D, "siesta_Hchain", "h_chain_vibra.bands"), os.path.join(D, "abinit", "trf2_5.abo")]
    r = subprocess.run(["node", str(f)] + arqs, capture_output=True, text=True, encoding="utf-8", timeout=300)
    assert r.returncode == 0, r.stderr
    W = json.loads(r.stdout)
    for fn in arqs:
        P = bm.ler_fonons(fn)
        w = W[os.path.basename(fn)]
        assert w["tp"] == bm.tipo_fonon(fn) and w["prog"] == P["programa"]
        if P["tipo"] == "dos":
            assert w["dos"] == pytest.approx(float(P["dos_prog"][1].sum()), rel=1e-12)
            continue
        assert w["nq"] == len(P["q"]) and w["soma"] == pytest.approx(float(P["freq"].sum()), rel=1e-12)
        assert w["zpe"] == pytest.approx(bm.fon_termo(P["freq"], P["w"], [298.15])["zpe"], rel=1e-12)
        if P["ir"] is not None:
            assert w["ir"] == pytest.approx(float(np.nansum(P["ir"][0])), rel=1e-12)
        if P["raman"] is not None:
            assert w["raman"] == pytest.approx(float(np.nansum(P["raman"][0])), rel=1e-12)
        if P.get("loto"):
            assert w["loto"][0][1] == pytest.approx(P["loto"][0][1])
        if P["tipo"] == "caminho" and os.path.basename(fn) != "trf2_5.abo":   # anaddb: na página o caminho vem do kPath
            assert w["labels"] == list(P["labels"])
