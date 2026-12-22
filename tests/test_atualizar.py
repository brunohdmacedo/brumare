"""Abrir o CapivaTeX instalado e verificar atualização do BrUMaRe (sem internet: o GitHub é simulado)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import brumare_gui as g  # noqa: E402


def test_candidatos_windows_e_mac():
    w = g.candidatos_app("capivatex", "win", {"LOCALAPPDATA": r"C:\Users\x\AppData\Local", "PROGRAMFILES": r"C:\Program Files"})
    assert any(c.endswith("CapivaTeX.exe") for c in w) and len(w) == 3
    m = g.candidatos_app("capivatex", "mac", {"HOME": "/Users/x"})
    assert m[0] == "/Applications/CapivaTeX.app" and m[1].replace("\\", "/") == "/Users/x/Applications/CapivaTeX.app"


def test_abrir_app_instalado_ou_site(monkeypatch):
    aberto = []
    monkeypatch.setattr(g.webbrowser, "open", lambda u: aberto.append(u))
    lancado = []
    r = g.abrir_app_irmao("capivatex", "mac", {"HOME": "/h"}, existe=lambda c: c == "/Applications/CapivaTeX.app", lancar=lancado.append)
    assert r == "app" and lancado == ["/Applications/CapivaTeX.app"] and not aberto
    r = g.abrir_app_irmao("capivatex", "mac", {"HOME": "/h"}, existe=lambda c: False, lancar=lancado.append)
    assert r == "site" and aberto == ["https://brunohdmacedo.tech/capivatex/"]


def _release(tag="v9.0.0"):
    d = "sha256:" + "a" * 64
    base = g.URL_DOWNLOAD + tag + "/"
    return {"tag_name": tag, "html_url": "https://github.com/x/y/releases/tag/" + tag, "body": "notas",
            "assets": [{"name": "BrUMaRe-9.0.0-macOS.dmg", "browser_download_url": base + "BrUMaRe-9.0.0-macOS.dmg", "digest": d},
                       {"name": "BrUMaRe-Setup-9.0.0.exe", "browser_download_url": base + "BrUMaRe-Setup-9.0.0.exe", "digest": d},
                       {"name": "BrUMaRe-9.0.0-Linux-x86_64.tar.gz", "browser_download_url": base + "x.tar.gz", "digest": d}]}


def test_versao_e_instalador_por_sistema():
    assert g.atualizacao_disponivel("9.0.0", "win", True, abrir=lambda u: _release()) is None
    assert g.atualizacao_disponivel("3.5.4", "win", True, abrir=lambda u: _release())["nome"] == "BrUMaRe-Setup-9.0.0.exe"
    assert g.atualizacao_disponivel("3.5.4", "mac", True, abrir=lambda u: _release())["nome"].endswith("macOS.dmg")
    r = g.atualizacao_disponivel("3.5.4", "linux", False, abrir=lambda u: _release())
    assert r["versao"] == "9.0.0" and not r["instalavel"] and r["pagina"].startswith("https://github.com/")
    assert g.versao_tupla("3.10.0") > g.versao_tupla("3.9.9")


def test_recusa_url_de_fora_e_hash_ruim():
    api = g.Api()
    assert api.instalar_atualizacao("https://evil.example/x.exe", "a" * 64) is False
    assert api.instalar_atualizacao(g.URL_DOWNLOAD + "v1/x.exe", "curto") is False
