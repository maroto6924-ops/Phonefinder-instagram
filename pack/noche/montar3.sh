#!/bin/bash
# Un reel con su guion: DATOS=... PY=... bash montar3.sh guion-lunes-18-ene.py A <fotogramas>   (deja DATOS/reel-A.mp4)
# Antes: prof.py (FOTOS="nAs0/1 …"), negro.py nAs01, plato.py A B, voces3.py. La 2lAl/2 va girada 90 grados como 2lAl2r.
A=$(cd "$(dirname "$0")" && pwd); cd "$DATOS" || exit 1; export GUION=$1; G=$2; N=$3; K=8
"$PY" "$A/son3.py" "$G"
for k in $(seq 0 $((K-1))); do echo "$((N*k/K)) $((N*(k+1)/K)) z${G}_$k.mp4"; done | xargs -P4 -L1 "$PY" "$A/noche.py" video
for k in $(seq 0 $((K-1))); do echo "file 'z${G}_$k.mp4'"; done > l$G.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i l$G.txt -i s$G.wav -map 0:v -map 1:a -af "aresample=192000,volume=${VOL:-1.5}dB,alimiter=limit=0.74:attack=2:release=60:level=false,aresample=48000" -vf scale=in_color_matrix=bt601:out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset medium -crf 18 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart reel-$G.mp4
