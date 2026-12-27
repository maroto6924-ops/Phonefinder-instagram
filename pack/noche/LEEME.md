# «3:07» (segunda versión)

Reel de 30 segundos: de noche suena un teléfono que no está enchufado, un disco marca solo 3-0-7, la caja cerrada se abre… y es una llamada comercial. «Ni desenchufado te libras.»

Todo sale de fotos reales de la colección, iluminadas con una linterna a partir de la profundidad de cada foto. El sonido se fabrica aquí y la voz es sintética (Piper, `es_ES-davefx`, datos CC0).

1. `prof.py`: prepara fotos, profundidad y recorte. Necesita `DATOS`, `ORIGINALES` y `MODELOS`, y `da.onnx` (Depth Anything V2) en `DATOS`.
2. `voz.py`: las dos frases del teléfono.
3. `mesa.py`: une cinco fotos hechas en la misma mesa en una sola mesa larga y coloca la caja abierta en el sitio de la cerrada.
4. `disco.py`: hace girar el disco transparente con los números quietos debajo.
5. `guion.py`: planos, linterna, cámara y textos. `montar.sh`: todo seguido. `portada.py`: portada.

Reparto: candelero con auricular de madera, Telcer Belle Époque, candelero de Coventry, Thomson-Houston, 20AL de latón, Standard Eléctrica de pared, candelero británico Nº 1 y teléfono de campaña F-1603.

# Reels del 18 al 24 de enero de 2027

El mismo motor con guion aparte (`GUION=…`), varias luces y varios teléfonos en la misma mesa:

- **Lunes, «Uno miente»** (`guion-lunes-18-ene.py`): interrogatorio bajo una lámpara que se balancea.
- **Miércoles, «Acaba de llegar»** (`guion-miercoles-20-ene.py`): luz de persiana sobre el Ericsson DBH 15.
- **Viernes, «Cuando apagas la luz, hablan»** (`guion-viernes-22-ene.py`): luz de luna y diálogo.

`plato.py` coloca los teléfonos en una mesa hecha con madera de las propias fotos. `negro.py` oscurece la baquelita sin tocar los números. `voces3.py` y `son3.py` hacen voces y sonido, `montar3.sh` monta cada reel y `portadas3.py` su portada. `luz.py` saca las fotos fijas iluminadas de los carruseles e historias (van en `<datos>/foto/luz`, con un archivo vacío del mismo nombre en `<datos>/corte/luz`).

En `DATOS` hacen falta `sans.ttf` y `bodoni.ttf` (las fuentes de `../fuentes` pasadas a TTF).

Opciones de plano nuevas: `col` y `acol` (color de la luz y del ambiente, en azul-verde-rojo), `luzf` (luz que se mueve), `gobo` (sombra de persiana), `bote`, `pie` y `rx` (el teléfono se mueve al hablar) y `ambf`. `GRANO` baja el grano para que el vídeo pese menos.
