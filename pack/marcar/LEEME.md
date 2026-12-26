# Reel «¿Qué número estamos marcando?»

La cámara marca 2-0-2-7 en cuatro teléfonos y entra por la tinta de cada número para salir en el siguiente.

- `marcar.py`: motor (OpenCV). `video a b salida.mp4` monta los fotogramas a..b; `ver hoja.png t1 t2…` saca una hoja de pruebas.
- `son.py`: sonido, con `../sonido.py`. `portada.py`: portada. `texto.txt`: texto de la publicación.
- `geo.json`: encaje de cada disco en su foto (perspectiva, paso y radio de los agujeros).
- `DATOS`: carpeta de trabajo. En `m/` van, por teléfono, la foto (`XXXX.png`), su recorte (`XXXX-a.png`), el número ampliado (`XXXX-up.npy`), `geo.json` y `bodoni.ttf`.
