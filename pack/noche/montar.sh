#!/bin/bash
# DATOS=carpeta de trabajo (fotos preparadas, da.onnx, sans.ttf, voz)   PY=python con opencv, numpy, pillow
A=$(cd "$(dirname "$0")" && pwd); cd "$DATOS" || exit 1; N=915; K=12
"$PY" "$A/mesa.py"; "$PY" "$A/son.py"
for k in $(seq 0 $((K-1))); do echo "$((N*k/K)) $((N*(k+1)/K)) q$(printf %02d $k).mp4"; done | xargs -P4 -L1 "$PY" "$A/noche.py" video
for k in $(seq 0 $((K-1))); do echo "file 'q$(printf %02d $k).mp4'"; done > l.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i a.wav -map 0:v -map 1:a -af "aresample=192000,alimiter=limit=0.76:attack=2:release=60:level=false,aresample=48000" -c:v libx264 -preset medium -crf 21 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t 30.5 reel.mp4
