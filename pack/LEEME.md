# Pack semanal de Instagram de PHONEFINDER (@phonefinderweb)

Cada domingo se entrega un ZIP con la semana siguiente entera: reels, carruseles, foto, historias y textos, en una carpeta por día.

## Cómo se hace el pack de un domingo

Trabaja fuera del repositorio (`T` = una carpeta temporal) y con `PY=$T/venv/bin/python`.

1. `git pull` en la rama `claude/pack-semanal`. Mira qué semana es la última de `semanas/`. Puede haber semanas ya entregadas por adelantado: esas no se rehacen.
2. `bash pack/instalar.sh $T`
3. `$PY -I pack/datos.py --desde <lunes de la semana en curso> --bajar $T/cat`. **Los teléfonos nuevos tienen prioridad:** al menos un reel, y otro contenido si hay más de uno.
4. Elige los temas y las fotos (reglas abajo) y recórtalas, unos 11 s por foto, en segundo plano y **un solo proceso** (usa unos 12 GB):
   `$PY -I pack/recorte.py $T/cat $T/modelos <id>/<n> <id>/<n> ...`
5. Mira los recortes (`pack/hoja.py salida.png 300 7 fotos...`). Un recorte malo se cambia por otra foto o se arregla con `clip`.
6. Escribe `pack/semanas/<lunes>.mjs` a partir de la última semana: es el guion con los textos incluidos.
7. `PY=$PY node pack/montar.mjs pack/semanas/<lunes>.mjs $T/cat $T/sal --muestra` y **mira todas las imágenes**. Ningún teléfono puede tapar una palabra, ningún texto salirse. El montador avisa con «TEXTO FUERA».
8. Sin `--muestra`, monta los vídeos (usa `--solo 1-lunes`, etc., para ir por partes). Comprueba con `ffprobe` que son 1080×1920, h264 y con sonido.
9. `python3 pack/empaquetar.py $T/sal phonefinder-semana-<lunes>.zip`. **El ZIP pesa siempre menos de 25 MB** (lo pidió el dueño); si no cupiera, se envían dos ZIP, cada uno por debajo de 25 MB. Envíalo con un resumen corto.
10. Guarda `semanas/<lunes>.mjs` en la rama `claude/pack-semanal`. Los vídeos y las fotos no se suben.

## Ritmo

- Lunes, miércoles y jueves o viernes: reel. Martes y sábado: carrusel. Una foto suelta si hay una fecha señalada.
- Dos historias al día, **normales: sin stickers, encuestas, tests, deslizadores ni cuentas atrás** (lo pidió el usuario el 24-12-2026). Cada una se publica tal cual y se entiende sola: una pieza con su dato, un detalle de cerca o el anuncio de lo que sale ese día. No plantean preguntas para votar ni dependen de la respuesta de otra historia, y el calendario no pide añadir nada. Las semanas anteriores al 18-01-2027 llevan stickers porque se entregaron antes: no las copies en esto.
- **Variar los teléfonos (lo ha pedido el usuario).** Antes de elegir, cuenta cuántas veces ha salido cada uno en `semanas/*.mjs` y en los reels sueltos (`marcar/`, `noche/`) y da prioridad a los que menos han salido. No repitas protagonista de las dos semanas anteriores.

## Series (alternarlas; no repetir la misma dos semanas seguidas salvo la primera)

| Serie | Gancho | Qué busca |
|---|---|---|
| Recién llegado | El dato raro de la pieza nueva | Seguidores y visitas a la web |
| Uno miente | Dos piezas, una imitación o dos épocas | Comentarios |
| ¿Qué es esto? | Un detalle muy de cerca | Que lo vean hasta el final |
| Un siglo en segundos | Muchas piezas seguidas con un sonido por corte | Que lo compartan |
| Guía de rastro | Un consejo para comprar bien | Que lo guarden |

Ninguna pieza protagoniza dos publicaciones en tres semanas si quedan otras sin usar.

## Estilo

- El teléfono recortado, grande, sobre fondo de estudio. Colores de la web: crema, topo, vino, café. Se alternan de un plano a otro.
- Títulos en Bodoni Moda, de 2 a 6 palabras: una pregunta, una afirmación que sorprenda o un dato. Texto pequeño en Instrument Sans, de 42 px o más.
- Reels de 10 a 17 s. En el primer fotograma ya se ven la pieza y el gancho. Corte cada 1 a 3 s, cada uno con su sonido.
- Lo importante entre los píxeles 250 y 1600 de alto: arriba y abajo tapa Instagram. En las historias no se deja hueco para stickers: la pieza y el texto llenan el encuadre.
- Portada del reel: lo importante dentro del recorte 3:4 central (240 a 1680).

## Reglas de los datos

- Solo se afirma lo que dice la ficha. Si la fecha es estimada, «hacia» o «entre… y…». Las atribuciones dudosas no se publican.
- No se inventan precios, rarezas ni anécdotas. No se publican precios salvo que el dueño lo pida.
- **Mira la foto antes que la ficha:** tarjetas del disco, chapas y etiquetas mandan. Si contradicen la ficha (por ejemplo, una tarjeta que dice «discar» es argentina, no española), no publiques el dato y avisa al dueño.
- La pieza no se retoca: solo cambian el fondo, la luz y el tamaño. En fotos ampliadas (menos de 1300 px) no se hacen primeros planos de logotipos ni letras pequeñas: el ampliador las deforma.
- Máximo 5 hashtags. Las palabras de búsqueda («teléfonos antiguos») van en la primera frase del texto.
- Textos en español de España, naturales y sin rayas largas.

## Archivos

`semanas/*-ideas.mjs` piezas sueltas fuera del pack semanal (guirnalda, nieve, cable, teléfonos que tocan una melodía) · `ayudas.mjs` atajos para los guiones (copia el estilo de la última semana) · `datos.py` lee la web · `recorte.py` quita el fondo y amplía · `lienzo.html` dibuja (capas explicadas dentro) · `sonido.py` sonidos propios, sin derechos de terceros · `montar.mjs` saca fotos y vídeos.

Modelos: BiRefNet (MIT) y Real-ESRGAN general x4v3 (BSD-3). Letras: Bodoni Moda e Instrument Sans (OFL).
