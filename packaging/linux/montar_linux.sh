#!/usr/bin/env bash
# BrUMaRe para Linux: gera dist/BrUMaRe-<versão>-Linux-x86_64.tar.gz (programa nativo, sem precisar do Python).
# Roda num Linux (no GitHub Actions ou no seu): bash packaging/linux/montar_linux.sh
# Precisa de: Python 3.10+ com numpy matplotlib pillow scipy scikit-image moyopy imagecodecs "pywebview>=5" pyinstaller.
# A janela abre em Chrome/Chromium/Edge/Brave em modo aplicativo; sem nenhum deles usa o pywebview (GTK ou Qt do sistema)
# e, por último, o navegador padrão. Por isso o programa não exige nenhuma biblioteca gráfica além das que o Linux já traz.
set -euo pipefail
cd "$(dirname "$0")/../.."
PY=${PYTHON:-python3}
V=$(sed -n 's/^VERSAO = "\(.*\)"$/\1/p' brumare.py)
ARQ=$(uname -m)
echo "BrUMaRe $V para Linux ($ARQ)"

$PY tools/montar_app.py                                    # interface offline (brumare_app/web)

COMUM=(--noconfirm --clean --onedir
       --collect-submodules skimage.measure --collect-data skimage --collect-data lazy_loader
       --collect-all moyopy --collect-all imagecodecs
       --exclude-module pandas --exclude-module IPython --exclude-module PyQt5 --exclude-module PyQt6
       --exclude-module PySide2 --exclude-module PySide6 --exclude-module notebook --exclude-module sympy)
$PY -m PyInstaller "${COMUM[@]}" --name BrUMaRe \
    --add-data "brumare_app/web:brumare_app/web" --add-data "assets:assets" \
    --collect-all webview brumare_gui.py
$PY -m PyInstaller "${COMUM[@]}" --console --name brumare-cli brumare.py

# pasta final: o programa, a linha de comando, o ícone, o atalho e o instalador
PAC="BrUMaRe-$V-Linux-$ARQ"
rm -rf "build/$PAC" && mkdir -p "build/$PAC"
cp -R dist/BrUMaRe "build/$PAC/BrUMaRe"
cp dist/brumare-cli/brumare-cli "build/$PAC/BrUMaRe/brumare-cli"
cp -R dist/brumare-cli/_internal/. "build/$PAC/BrUMaRe/_internal/" 2>/dev/null || true
cp assets/brumare-256.png "build/$PAC/brumare.png"
cp packaging/linux/brumare.desktop packaging/linux/instalar.sh packaging/linux/LEIA-ME.txt "build/$PAC/"
chmod +x "build/$PAC/instalar.sh" "build/$PAC/BrUMaRe/BrUMaRe" "build/$PAC/BrUMaRe/brumare-cli"
rm -f "dist/$PAC.tar.gz"
tar -C build -czf "dist/$PAC.tar.gz" "$PAC"
echo "pronto: dist/BrUMaRe/BrUMaRe e dist/$PAC.tar.gz"
