"""Voz del telefono: Piper, voz es_ES-davefx-medium (datos CC0). Necesita piper-tts y el modelo en DATOS."""
import os,wave,numpy as np
from piper import PiperVoice,SynthesisConfig
S=os.environ['DATOS']+'/'; v=PiperVoice.load(S+'es_ES-davefx-medium.onnx',S+'es_ES-davefx-medium.onnx.json')
for n,x in [('v12','Hola, buenas noches.'),('v21','¿Es usted el titular de la línea?')]:   # cada toma sale distinta: escucharla
    a=np.concatenate([c.audio_float_array for c in v.synthesize(x,SynthesisConfig(length_scale=1.08,noise_scale=.6,noise_w_scale=.8))]); w=wave.open(S+n+'.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050); w.writeframes((a/np.abs(a).max()*30000).astype('<i2').tobytes()); w.close()
