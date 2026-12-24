#!/bin/bash
# Prepara lo necesario en una carpeta de trabajo:  bash instalar.sh /ruta/trabajo
set -e; T="$1"; AQUI="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$T/modelos"
[ -x "$T/venv/bin/python" ] || python3 -m venv "$T/venv"
"$T/venv/bin/pip" install -q --disable-pip-version-check onnxruntime numpy pillow scipy
cp "$AQUI/modelos/ampliador.onnx" "$T/modelos/"
M="$T/modelos/birefnet-lite.onnx"
[ "$(stat -c %s "$M" 2>/dev/null)" = 224005088 ] || curl -fsSL --retry 3 -o "$M" https://github.com/danielgatis/rembg/releases/download/v0.0.0/BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx
echo "Listo: $T"
