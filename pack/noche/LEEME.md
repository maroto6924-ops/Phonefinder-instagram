# «3:07» (segunda versión)

Reel de 30 segundos: de noche suena un teléfono que no está enchufado, un disco marca solo 3-0-7, la caja cerrada se abre… y es una llamada comercial. «Ni desenchufado te libras.»

Todo sale de fotos reales de la colección, iluminadas con una linterna a partir de la profundidad de cada foto. El sonido se fabrica aquí y la voz es sintética (Piper, `es_ES-davefx`, datos CC0).

1. `prof.py`: prepara fotos, profundidad y recorte. Necesita `DATOS`, `ORIGINALES` y `MODELOS`, y `da.onnx` (Depth Anything V2) en `DATOS`.
2. `voz.py`: las dos frases del teléfono.
3. `mesa.py`: une cinco fotos hechas en la misma mesa en una sola mesa larga y coloca la caja abierta en el sitio de la cerrada.
4. `disco.py`: hace girar el disco transparente con los números quietos debajo.
5. `guion.py`: planos, linterna, cámara y textos. `montar.sh`: todo seguido. `portada.py`: portada.

Reparto: candelero con auricular de madera, Telcer Belle Époque, candelero de Coventry, Thomson-Houston, 20AL de latón, Standard Eléctrica de pared, candelero británico Nº 1 y teléfono de campaña F-1603.
