"""Voces de los reels del 18 al 24 de enero (Piper). En DATOS/voces: un .onnx y un .onnx.json por voz.
davefx: CC0 · carlfm: dominio publico · ald: Unlicense · claude: Apache 2.0. Escuchar cada toma: sale distinta cada vez."""
import os,wave,numpy as np
from piper import PiperVoice,SynthesisConfig
S=os.environ['DATOS']+'/'; V={k:PiperVoice.load(f'{S}voces/{v}.onnx',f'{S}voces/{v}.onnx.json') for k,v in dict(d='es_ES-davefx-medium',a='es_MX-ald-medium',m='es_MX-claude-high').items()}
L=[('l1b','a','¿Se ha ido ya?',1.25),('l2','d','Sí. Mañana llega uno nuevo.',1.12),('l3','m','¿Y tiene disco?',1.05),('l4','d','No.',1.2),('l5b','a','¿Y cable?',1.2),('l6','d','Tampoco.',1.15),('l7b','a','¡Pobrecito!',1.3),('l8','m','¡Calla! ¡Que vuelve!',1.08),
 ('s1b','a','Soy de hacia mil novecientos veinte.',1.12),('s2','d','Yo estuve en la Segunda Guerra Mundial.',1.05),('s3','m','No sirvo para marcar.',1.05),('p1','d','¿Diga?',1.15)]
for n,v,x,l in L:
    a=np.concatenate([c.audio_float_array for c in V[v].synthesize(x,SynthesisConfig(length_scale=l,noise_scale=.5,noise_w_scale=.6))]); w=wave.open(S+n+'.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(V[v].config.sample_rate); w.writeframes((a/np.abs(a).max()*30000).astype('<i2').tobytes()); w.close()
