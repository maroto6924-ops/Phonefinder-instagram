"""Quita el fondo de las fotos: orig/<id>/<n>.jpg -> cutouts en corte/<id>/<n>.webp (con transparencia).
Las fotos pequenas (lado mayor < 1300) se amplian antes x4 y se reducen a 1800 px de alto.
Uso: python recorte.py <carpeta de datos> <carpeta de modelos> [id/n ...]   (sin lista: todas las que falten)"""
import sys, os, glob, time
import numpy as np, onnxruntime as ort
from PIL import Image
from scipy import ndimage as ni

S, M, pedidas = (sys.argv + ['', ''])[1], (sys.argv + ['', ''])[2], sys.argv[3:]
ALTO = 1800

def sesion(f):
    o = ort.SessionOptions(); o.intra_op_num_threads = os.cpu_count(); o.enable_cpu_mem_arena = False; o.enable_mem_pattern = False
    return ort.InferenceSession(os.path.join(M, f), o, providers=['CPUExecutionProvider'])

seg = sr = None

def ampliar(im):
    global sr
    sr = sr or sesion('ampliador.onnx')
    x = np.asarray(im, 'f4').transpose(2, 0, 1)[None] / 255
    y = sr.run(None, {'x': x})[0][0].clip(0, 1).transpose(1, 2, 0)
    g = Image.fromarray((y * 255 + .5).astype('uint8'))
    g.thumbnail((ALTO, ALTO), Image.LANCZOS)
    return g

def mascara(im):
    global seg
    seg = seg or sesion('birefnet-lite.onnx')
    a = np.asarray(im.resize((1024, 1024), Image.LANCZOS), 'f4') / 255
    a = ((a - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype('f4')
    y = seg.run(None, {seg.get_inputs()[0].name: a})[0][0, 0]
    if y.min() < -.01 or y.max() > 1.01: y = 1 / (1 + np.exp(-y))
    m = np.asarray(Image.fromarray((y * 255).astype('uint8')).resize(im.size, Image.LANCZOS), 'f4') / 255
    # fuera los trozos sueltos: solo quedan las piezas de mas del 1,5 % de la mayor
    et, n = ni.label(m > .35)
    if n > 1:
        t = ni.sum(np.ones_like(m), et, range(1, n + 1)); malas = [i + 1 for i in range(n) if t[i] < t.max() * .015]
        if malas: m[ni.binary_dilation(np.isin(et, malas), iterations=6)] = 0
    return np.clip((m - .06) / .88, 0, 1)

def limpiar_borde(rgb, m):
    """Sustituye el color del borde (contaminado por mesa y pared) por el del interior mas cercano."""
    solido = m > .97
    if not solido.any(): return rgb
    i = ni.distance_transform_edt(~solido, return_distances=False, return_indices=True)
    dentro = rgb[i[0], i[1]]
    k = np.clip((1 - m) * 1.4, 0, 1)[..., None]
    return rgb * (1 - k) + dentro * k

def difuminar(im, largo=90):
    """Un cordon cortado por el borde de la foto se desvanece en lugar de acabar en seco."""
    a = np.asarray(im).copy(); al = a[..., 3].astype('f4')
    for k in range(4):                      # izquierda, arriba, derecha, abajo (se gira la imagen)
        r = np.rot90(al, -k).copy(); et, n = ni.label(r[:, 0:3].max(1) > 200)
        for i in range(1, n + 1):
            f = np.where(et == i)[0]
            if len(f) > r.shape[0] * .09: continue
            y0, y1 = max(f[0] - 70, 0), f[-1] + 70; L = min(largo, r.shape[1])
            r[y0:y1, :L] *= np.linspace(0, 1, L) ** 1.3
        al = np.rot90(r, k)
    a[..., 3] = al; return Image.fromarray(a, 'RGBA')

if __name__ != '__main__': lista = []
else: lista = [f'{S}/orig/{p}.jpg' for p in pedidas] or sorted(glob.glob(S + '/orig/*/*.jpg'), key=lambda f: (f[-5] != '1', f))
for f in lista:
    sal = f.replace('/orig/', '/corte/').replace('.jpg', '.webp'); foto = f.replace('/orig/', '/foto/')
    if os.path.exists(sal): continue
    t = time.time(); im = Image.open(f).convert('RGB')
    if max(im.size) < 1300: im = ampliar(im)
    for d in (sal, foto): os.makedirs(os.path.dirname(d), exist_ok=True)
    im.save(foto, quality=93)
    m = mascara(im); rgb = limpiar_borde(np.asarray(im, 'f4'), m)
    rgba = Image.fromarray(np.dstack([rgb, m * 255]).clip(0, 255).astype('uint8'), 'RGBA')
    rgba = difuminar(rgba)              # antes de recortar: aqui el borde es el de la foto
    caja = rgba.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()
    if caja: rgba = rgba.crop(caja)
    rgba.save(sal, quality=90, method=4)
    print(os.path.relpath(sal, S), rgba.size, round(time.time() - t, 1), flush=True)
