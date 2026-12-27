"""Crea el ZIP de la semana SIEMPRE por debajo de 25 MB (limite pedido por el dueno; se apunta a 24).
 python empaquetar.py <carpeta de salida del montador> <destino.zip> [calidad JPEG, 90 si no se dice; con 3 reels, 82]
Las imagenes van en JPEG 90 y lo que queda se reparte entre los reels segun su duracion (dos pasadas). No toca los originales."""
import os, shutil, subprocess, sys, tempfile, zipfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
LIMITE, META = 25_000_000, 24_400_000
ent, zp = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
def ff(*a): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def hacer(meta, q):
    with tempfile.TemporaryDirectory() as t:
        vid, fijo = [], 0
        for r, _, fs in os.walk(ent):
            for f in fs:
                o = os.path.join(r, f); d = os.path.join(t, os.path.relpath(o, ent)); os.makedirs(os.path.dirname(d), exist_ok=True)
                if f.endswith('.mp4'): vid.append((o, d)); continue
                if f.endswith('.jpg'): Image.open(o).save(d, quality=q, optimize=True, progressive=True)
                else: shutil.copy(o, d)
                fijo += os.path.getsize(d) + 300
        seg = sum(dur(o) for o, _ in vid); kb = min(9000, int((meta - fijo) * 8 / seg / 1000 * .97) - 160) if vid else 0
        if vid and kb < 1200: return None, kb
        def uno(p):
            o, d = p; log = d + '.log'; c = ['-i', o, '-c:v', 'libx264', '-preset', 'slower', '-b:v', f'{kb}k', '-maxrate', f'{kb*3}k', '-bufsize', f'{kb*4}k', '-pix_fmt', 'yuv420p', '-threads', '2', '-passlogfile', log]
            ff(*c, '-pass', '1', '-an', '-f', 'null', '-'); ff(*c, '-pass', '2', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', d)
            for x in os.listdir(os.path.dirname(d)):
                if '.log' in x: os.remove(os.path.join(os.path.dirname(d), x))
        with ThreadPoolExecutor(2) as ex: list(ex.map(uno, vid))
        if os.path.exists(zp): os.remove(zp)
        with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
            for r, _, fs in sorted(os.walk(t)):
                for f in sorted(fs): z.write(os.path.join(r, f), os.path.relpath(os.path.join(r, f), t))
        return os.path.getsize(zp), kb
Q = int(sys.argv[3]) if len(sys.argv) > 3 else 90
for meta, q in ((META, Q), (META * .93, min(Q, 85)), (META * .85, 78)):
    n, kb = hacer(meta, q)
    if n and n < LIMITE: print(f'{zp}: {n/1e6:.1f} MB (video a {kb} kb/s, imagenes JPEG {q})'); break
else: sys.exit('No cabe en 25 MB: divide la semana en dos ZIP')
