#!/usr/bin/env bash
# Instala o BrUMaRe para o seu usuário (sem sudo): ~/.local/opt/brumare, atalho no menu e comandos no PATH.
# Desinstalar:  bash instalar.sh --remover
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
DEST="${HOME}/.local/opt/brumare"
BIN="${HOME}/.local/bin"
APPS="${HOME}/.local/share/applications"
if [ "${1:-}" = "--remover" ]; then
  rm -rf "$DEST" "$BIN/brumare" "$BIN/brumare-gui" "$APPS/brumare.desktop"
  echo "BrUMaRe removido."; exit 0
fi
mkdir -p "$DEST" "$BIN" "$APPS"
rm -rf "$DEST/BrUMaRe"
cp -R "$AQUI/BrUMaRe" "$DEST/BrUMaRe"
cp "$AQUI/brumare.png" "$DEST/brumare.png"
ln -sf "$DEST/BrUMaRe/BrUMaRe" "$BIN/brumare-gui"
ln -sf "$DEST/BrUMaRe/brumare-cli" "$BIN/brumare"
sed "s#@DIR@#$DEST#g" "$AQUI/brumare.desktop" > "$APPS/brumare.desktop"
chmod +x "$APPS/brumare.desktop"
command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database "$APPS" >/dev/null 2>&1 || true
echo "BrUMaRe instalado em $DEST"
echo "Abra pelo menu de aplicativos, ou rode: brumare-gui   (janela)   |   brumare pasta_do_calculo   (linha de comando)"
case ":$PATH:" in *":$BIN:"*) ;; *) echo "Atenção: $BIN não está no PATH; acrescente 'export PATH=\"\$HOME/.local/bin:\$PATH\"' ao ~/.bashrc.";; esac
