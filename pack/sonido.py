"""Sonido propio, sin derechos de nadie. Entrada: JSON [{s,t,d?,g?}], duracion y salida wav.
 clic: tope del disco · rueda: el disco volviendo (d segundos) · timbre: timbre de dos campanas (d segundos)
 campana: campanada · golpe: golpe grave de corte · sube: susurro que crece (d segundos) · tono: tono de linea (d segundos)
 nota: timbre afinado en f Hz (d segundos) · cascabel · bajo: nota grave en f Hz"""
import sys, json, numpy as np, wave
R = 48000; ev, dur, sal = json.loads(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = np.random.default_rng(3); n = int(dur * R); m = np.zeros(n + R * 4)
def pon(x, t, g=1.):
    i = int(max(t, 0) * R); m[i:i + len(x)] += x[:len(m) - i] * g
def t_(d): return np.arange(int(d * R)) / R
def clic(f=1):
    t = t_(.05); return (rng.normal(size=len(t)) * np.exp(-t * 900) * .5 + sum(a * np.sin(2*np.pi*q*f*t) * np.exp(-t*k) for q, a, k in [(1850,.5,160),(3300,.35,240),(640,.4,120)]))
def gong(f, d=1.1):
    t = t_(d); return sum(a * np.sin(2*np.pi*f*r*t + r) * np.exp(-t*k) for r, a, k in [(1,.6,4),(1.006,.4,4.4),(2.74,.45,7),(5.2,.25,13),(8.1,.1,24)])
def bp(x, a, b):
    F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1/R); F *= np.exp(-((np.log(q+1) - np.log((a*b)**.5)) / np.log(b/a))**2 * 2); return np.fft.irfft(F, len(x))
for e in ev:
    s, t, d, g = e['s'], e['t'], e.get('d', 1), e.get('g', 1)
    if s == 'clic': pon(clic(e.get('f', 1)), t, .5*g)
    elif s == 'rueda':
        x = bp(rng.normal(size=int(d*R)), 700, 2600); x *= .10 / (np.abs(x).max()+1e-9) * np.sin(np.pi*np.linspace(0,1,len(x)))**.4; pon(x, t, g*1.6)
        for k in np.arange(0, d, .1): pon(clic(1.15 + .1*rng.random()), t+k, .26*g)
        pon(clic(.7), t+d, .5*g)
    elif s == 'timbre':
        a, b = gong(1180), gong(1430)
        for i, k in enumerate(np.arange(0, d, 1/22)): pon(a if i % 2 else b, t+k, .13*g*(.85+.3*rng.random()))
    elif s == 'campana':
        u = t_(3.2); f = 311
        pon(sum(a*np.sin(2*np.pi*f*r*u)*np.exp(-u*k) for r,a,k in [(.5,.5,1.1),(1,.6,1.6),(1.19,.45,1.9),(1.5,.25,2.4),(2,.5,2.6),(2.51,.2,4),(3.01,.18,5),(4.1,.12,8)]) * np.minimum(u*900,1), t, .3*g)
        pon(clic(.5), t, .25*g)
    elif s == 'golpe':
        u = t_(.35); pon(np.sin(2*np.pi*(52*u + 9*(1-np.exp(-u*30))))*np.exp(-u*13), t, .75*g); pon(clic(.6), t, .18*g)
    elif s == 'tono':                       # tono de linea, 425 Hz
        u = t_(d); x = np.sin(2*np.pi*425*u) + .25*np.sin(2*np.pi*850*u); pon(bp(x, 300, 1400)*np.minimum(1, np.minimum(u, d-u)*60), t, .16*g)
    elif s == 'sube':
        x = bp(rng.normal(size=int(d*R)), 400, 5000); x /= np.abs(x).max(); pon(x*np.linspace(0,1,len(x))**3, t, .35*g)
    elif s == 'nota':                       # timbre afinado en f (Hz): tres golpes rapidos, como un telefono, y la cola
        x = gong(e['f'], 1.0) * np.exp(-t_(1.0) * 3.5)   # cola corta: que no tape la nota siguiente
        for i, k in enumerate(np.arange(0, d, .046)): pon(x, t+k, (.34 if i == 0 else .15)*g)
    elif s == 'cascabel':
        u = t_(.16); x = bp(rng.normal(size=len(u)), 6000, 12000); x /= np.abs(x).max(); pon(x*np.exp(-u*26), t, .16*g)
    elif s == 'bajo':
        u = t_(.5); f = e['f']; pon((np.sin(2*np.pi*f*u) + .35*np.sin(4*np.pi*f*u) + .12*np.sin(6*np.pi*f*u))*np.exp(-u*7)*np.minimum(u*400, 1), t, .3*g)
    else: sys.exit('sonido desconocido ' + s)
def rev(k):
    r = np.random.default_rng(k); u = t_(1.1); h = r.normal(size=len(u))*np.exp(-u*5.5); h /= np.sqrt((h**2).sum()); L = len(m)+len(h)
    return np.fft.irfft(np.fft.rfft(m, L)*np.fft.rfft(h, L), L)[:n]
amb = np.cumsum(np.random.default_rng(5).normal(size=n)); amb -= np.convolve(amb, np.ones(2400)/2400, 'same'); amb *= .012/(np.abs(amb).max()+1e-9)  # aire de sala: sin silencio digital
m[:n] += amb
st = np.stack([m[:n] + .16*rev(1), m[:n] + .16*rev(2)], 1)
f = int(.25*R); st[-f:] *= np.linspace(1, 0, f)[:, None]
st = np.tanh(st / (np.abs(st).max()+1e-9) * 1.3) * .8
with wave.open(sal, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((st*32767).astype('<i2').tobytes())
