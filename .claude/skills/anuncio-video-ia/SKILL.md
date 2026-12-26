---
name: anuncio-video-ia
description: Convierte fotos (una persona y un producto, o solo el producto) y una idea corta en un anuncio de vídeo vertical estilo UGC, con un prompt por etapas listo para un generador de vídeo con IA y, si hay uno conectado (Buzzy u otro), el vídeo generado. Usar siempre que el usuario pida un anuncio, spot, reel, TikTok, story o vídeo promocional de un producto, servicio o negocio, un vídeo "tipo UGC" o selfie, un prompt para generar vídeo, animar la foto de un producto, o mencione Buzzy, Seedance, Kling o similares. No usar para editar un vídeo ya grabado ni para textos publicitarios sin vídeo.
---

# Anuncio de vídeo con IA

La idea central: los generadores fallan cuando se les pide "un anuncio chulo". Funcionan mejor si se les dice qué usar de cada imagen, y si la acción se divide en etapas cortas donde cada una empieza como acabó la anterior.

## 1. Entender el encargo

Hace falta: producto o servicio, qué hace la persona, y las imágenes. Lo demás se supone y se dice en una línea, para que el usuario solo corrija:

- Formato vertical 9:16, unos 12 segundos, 3 etapas
- Cámara selfie sujeta con una mano, luz natural, interior sencillo
- Una frase corta en español de España
- Red: Instagram o TikTok

Mirar las imágenes de verdad antes de describirlas. Si el producto se ve borroso, cortado o con el texto ilegible, pedir otra foto: la etiqueta es lo que peor reproducen estos modelos. Si no hay foto de persona, usar un personaje ficticio descrito con palabras, o solo manos y producto.

**Persona de la foto:** tiene que ser el usuario o un adulto que haya dado permiso para salir en un anuncio hecho con IA. Si no está claro, preguntarlo una vez. No usar famosos, fotos sacadas de redes ni menores; ofrecer en su lugar un personaje ficticio. No recrear la voz de una persona real sin su permiso.

## 2. Elegir el gancho

Los dos primeros segundos deciden si alguien se queda. Proponer 3 ganchos de una línea, recomendar uno y seguir con él salvo que el usuario quiera elegir. Tipos que suelen encajar: acción ya empezada, problema reconocible, detalle del producto muy cerca, o resultado antes que explicación.

## 3. Escribir el prompt

Escribirlo en inglés, que suele dar mejor resultado, con los diálogos en su idioma. Plantilla:

```
[Material Roles]
<Person> corresponds to @Image 1. Use only face, hairstyle and body build. Do not use the background.
<Product> corresponds to @Image 2. Use only its structure, color and logo design. Do not use the background.

[Generation Goal]
Generate a {12}-second vertical 9:16 UGC-style selfie video ad. The central subject is <Person>, and the primary event is {acción principal}.

[Stage 1] (0-4s)
Initial state: {postura, encuadre, dónde está el producto, luz}
Primary event: {una sola acción}
End state: {cómo queda todo exactamente}

[Stage 2] (4-8s)
Continue from the previous stage: same framing, same grip on <Product>, same lighting.
Primary event: {una sola acción}
End state: {...}

[Stage 3] (8-12s)
Continue from the previous stage: {lo que se mantiene}
Primary event: {reacción o cierre, con el producto visible}
Dialogue (Spanish from Spain, natural tone): "{frase corta}"
End state: {plano final con el producto legible}

[Camera and Look]
Handheld phone selfie, slight natural shake, soft daylight, realistic skin texture, no filters.

[Audio]
{sonidos reales de la acción}. No background music.

[Constraints]
Keep <Person>'s identity and <Product>'s shape, colors and logo consistent in every stage. Natural hands with five fingers. No on-screen text, subtitles or extra logos.
```

Por qué está hecho así:
- **Una acción por etapa.** Dos a la vez se mezclan o se saltan.
- **El estado final de una etapa es el inicial de la siguiente.** Así el objeto no cambia de mano ni desaparece.
- **Decir qué no usar de cada foto.** Si no, se cuela el fondo.
- **Textos, precio y logo se añaden después** en el editor, porque la IA suele escribirlos mal.
- **La frase tiene que caber:** unas 2 o 3 palabras por segundo.

Adaptar las etiquetas de imagen (`@Image 1`) y la duración a lo que admita el generador. Si solo hace clips más cortos, entregar un prompt por etapa y usar el último fotograma como inicio del siguiente.

Para un servicio o una tienda, cambiar la acción: en una barbería, sentarse, corte y mirarse al espejo; en una tienda de móviles, sacar el teléfono, encenderlo y enseñar el detalle.

## 4. Generar el vídeo

**Si hay un generador conectado:** mirar sus herramientas y lo que admite. Antes de generar, decir modelo, duración y coste en créditos si se puede consultar, y esperar el visto bueno, porque cada intento suele gastar dinero del usuario. Subir fotos de una persona a un servicio externo también requiere que el usuario lo sepa. Hacer un solo vídeo, revisarlo y corregir antes de lanzar variantes.

**Si no hay ninguno:** entregar el prompt listo para copiar, decir qué imagen va en cada posición, y no dar a entender que el vídeo está hecho. Para conectar Buzzy, el usuario añade en claude.ai un conector personalizado con nombre `Buzzy` y dirección `https://mcp.buzzy.now/mcp`, e inicia sesión con su cuenta. Es un servicio de terceros: conviene comprobar precio, caducidad de créditos y derechos de uso comercial antes de pagar.

## 5. Revisar

Mirar el resultado, por fotogramas si hace falta: cara igual en todo el vídeo, manos, etiqueta y logo, objeto que no salta, labios con la voz, y producto reconocible en los dos primeros segundos. Si algo falla, cambiar solo la etapa afectada.

## 6. Publicar sin problemas

- **No fingir un cliente.** El vídeo puede enseñar el producto con gracia, pero una persona generada no puede decir "lo uso desde hace meses" ni dar una reseña u opinión como si fuera un comprador real. Es publicidad engañosa. Usar frases sobre el producto, no experiencias inventadas.
- **Avisar de que está hecho con IA.** En la UE es exigible desde agosto de 2026 para vídeos realistas que parezcan auténticos. Activar la etiqueta de IA de la red y añadir un aviso visible, como "Vídeo creado con IA".
- **Solo afirmaciones ciertas** sobre precio, garantía, estado o resultados. Especial cuidado con salud, alcohol, juego y productos para menores.
- Música y marcas ajenas, solo con licencia o permiso.

## Entrega

1. Supuestos, en dos líneas
2. Gancho elegido y los otros dos
3. Prompt en un bloque para copiar
4. Texto de la publicación, texto en pantalla y llamada a la acción, con el aviso de IA
5. El vídeo, si se ha generado, o qué falta para generarlo
