#!/usr/bin/env bash
# BrUMaRe para macOS: gera dist/BrUMaRe.app e dist/BrUMaRe-<versão>-macOS.dmg.
# Roda num Mac (no GitHub Actions ou no seu): bash packaging/macos/montar_mac.sh
# Precisa de: Python 3.10+ com numpy matplotlib pillow scipy scikit-image moyopy imagecodecs "pywebview>=5" pyinstaller.
# O app é gerado para a arquitetura do Mac que compila (Apple Silicon no GitHub: macos-15).
set -euo pipefail
cd "$(dirname "$0")/../.."
PY=${PYTHON:-python3}
V=$(sed -n 's/^VERSAO = "\(.*\)"$/\1/p' brumare.py)
echo "BrUMaRe $V para macOS ($(uname -m))"

$PY tools/montar_app.py                                    # interface offline (brumare_app/web)

# ícone .icns a partir do PNG de 1024 px
rm -rf build/brumare.iconset && mkdir -p build/brumare.iconset
for s in 16 32 128 256 512; do
  sips -z $s $s assets/brumare-1024.png --out "build/brumare.iconset/icon_${s}x${s}.png" >/dev/null
  d=$((s * 2)); sips -z $d $d assets/brumare-1024.png --out "build/brumare.iconset/icon_${s}x${s}@2x.png" >/dev/null
done
iconutil -c icns build/brumare.iconset -o build/brumare.icns

COMUM=(--noconfirm --clean --onedir
       --collect-submodules skimage.measure --collect-data skimage --collect-data lazy_loader
       --collect-all moyopy --collect-all imagecodecs
       --exclude-module pandas --exclude-module IPython --exclude-module PyQt5 --exclude-module PyQt6
       --exclude-module PySide2 --exclude-module PySide6 --exclude-module notebook --exclude-module sympy)
$PY -m PyInstaller "${COMUM[@]}" --windowed --name BrUMaRe --icon build/brumare.icns \
    --osx-bundle-identifier tech.brunohdmacedo.brumare \
    --add-data "brumare_app/web:brumare_app/web" --add-data "assets:assets" \
    --collect-all webview brumare_gui.py
$PY -m PyInstaller "${COMUM[@]}" --console --name brumare-cli brumare.py

# Info.plist: versão, nome em português, tela Retina, macOS 11 ou mais novo
P=dist/BrUMaRe.app/Contents/Info.plist
pl() { /usr/libexec/PlistBuddy -c "Set :$1 $3" "$P" 2>/dev/null || /usr/libexec/PlistBuddy -c "Add :$1 $2 $3" "$P"; }
pl CFBundleShortVersionString string "$V"
pl CFBundleVersion string "$V"
pl CFBundleDisplayName string "BrUMaRe"
pl NSHighResolutionCapable bool true
pl LSMinimumSystemVersion string "11.0"
pl NSHumanReadableCopyright string "Bruno H. D. Macedo · GPL-3.0-or-later"

# Assinatura local (ad hoc): necessária no Apple Silicon. Sem conta de desenvolvedor Apple, o macOS
# pede confirmação na primeira abertura (botão direito → Abrir). Com uma conta, troque "-" pela identidade
# "Developer ID Application: ..." e faça a notarização (xcrun notarytool).
codesign --force --deep --sign - dist/BrUMaRe.app

# .dmg: o app, um atalho para Aplicativos, a linha de comando e as instruções
rm -rf build/dmg && mkdir -p build/dmg
cp -R dist/BrUMaRe.app build/dmg/
ln -s /Applications build/dmg/Aplicativos
cp -R dist/brumare-cli build/dmg/linha-de-comando
cp packaging/macos/LEIA-ME.txt build/dmg/
rm -f "dist/BrUMaRe-$V-macOS.dmg"
hdiutil create -volname "BrUMaRe $V" -srcfolder build/dmg -ov -format UDZO "dist/BrUMaRe-$V-macOS.dmg"
echo "pronto: dist/BrUMaRe.app e dist/BrUMaRe-$V-macOS.dmg"
