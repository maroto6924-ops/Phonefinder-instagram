---
name: diseno-web-premium
description: Dirección de arte y ejecución visual para que una web parezca hecha por un estudio y no una plantilla de IA, en 3 pasos (dirección visual, componentes de calidad con 21st.dev, construcción y pulido con capturas). Usar siempre que el usuario pida una web bonita, moderna, premium, impactante, con animaciones o "como la del vídeo", diga que su web se ve genérica, sosa o hecha con IA, quiera mejorar un hero o una landing, copiar el estilo de una referencia, o mencione 21st.dev o Magic MCP. No usar para lógica de backend, ni para textos o SEO sin cambios visuales.
---

# Diseño web premium

La idea central: el aspecto genérico viene de no decidir. Si no se elige una dirección, salen siempre el mismo degradado, las mismas tres tarjetas y la misma letra. Primero se decide, luego se buscan buenas piezas y al final se pule mirando el resultado.

Si está disponible la skill `web-como-agencia`, ella define estructura, textos y lógica; esta se ocupa de cómo se ve.

## Paso 1. Dirección visual

Antes de programar, leer lo que exista (marca, logo, fotos, estilos, web actual) y escribir en pocas líneas:

- **Concepto:** una frase con la sensación buscada y de dónde sale (el oficio, el lugar, el producto). "Taller de precisión, acero y luz fría" sirve; "moderno y limpio" no, porque vale para cualquiera.
- **Color:** fondo, texto, un color dominante y un acento, con valores concretos. Mejor uno que mande que cinco repartidos.
- **Tipografía:** una fuente con carácter para titulares y otra legible para el texto, con contraste claro de tamaño y peso.
- **Composición:** la idea de maquetación del hero y cómo cambia el ritmo entre secciones.
- **Elemento memorable:** una sola cosa que se recuerde (una imagen, una forma, un titular enorme, una interacción).
- **Movimiento:** qué se anima y para qué.

Si el usuario aporta una referencia, extraer sus principios (proporción, contraste, ritmo) y aplicarlos a su marca. No copiar logotipos, textos, imágenes ni el diseño calcado de otra empresa.

En una web nueva o un rediseño completo, enseñar 2 o 3 direcciones realmente distintas y que el usuario elija. En un retoque, respetar la marca actual y seguir.

## Paso 2. Componentes de calidad

Buscar piezas ya resueltas para lo complejo (heros, menús, galerías, fondos, tablas de precios) y adaptarlas.

**Con 21st.dev**, si sus herramientas están conectadas:
- `search` para buscar, que es gratis, y `get_component` para traer el código, que gasta un desbloqueo (el plan gratuito daba 2 al día en diciembre de 2026). Elegir bien antes de traer. `get_inspiration` da referencias y `search_logo` logotipos.
- `generate` y otras funciones de IA alojadas pueden depender del plan o gastar créditos: comprobar `get_usage` y preguntar antes de usarlas.

**Si no están conectadas**, no detenerse: construir los componentes a mano. Si aportaría de verdad, explicar cómo conectarlo:
- En su ordenador: `npx @21st-dev/cli@latest init --client claude`, que inicia sesión en el navegador sin necesidad de clave
- En una sesión en la nube hace falta una clave de https://21st.dev/mcp, guardada como credencial del entorno, y que el host `21st.dev` esté permitido
- El antiguo Magic MCP (`@21st-dev/magic`) está sustituido y sus claves viejas ya no funcionan. Si algo falla, mirar la documentación actual, porque cambia a menudo.
- La clave es secreta: no escribirla en el código, en un commit ni en el chat.

Al incorporar una pieza externa:
- Leer el código antes de usarlo y revisar su licencia y las dependencias que añade.
- Pasarla a los colores, letras, espacios y radios del proyecto. Varias piezas sin adaptar parecen un collage.
- Muchas son de React y Tailwind. Si el proyecto usa otra cosa, reproducir la idea en su tecnología en lugar de cambiarla.

## Paso 3. Construir y pulir

Construir el hero primero, porque fija el tono, y extender después al resto. Usar variables para color, letra y espacio.

Hacer capturas en móvil (390 px) y escritorio (1440 px), mirarlas con ojo crítico y corregir. Repetir hasta que no quede nada evidente. Leer el código no basta: los fallos de diseño solo se ven en pantalla.

Señales de diseño genérico, a evitar salvo que la dirección las justifique:
- Degradado morado o azul, brillos y cristal esmerilado por defecto
- Todo centrado, y secciones idénticas de tres tarjetas con icono
- Emojis como iconos, o etiquetas pequeñas encima de cada título
- Mismo radio, sombra y espacio en todo, sin jerarquía
- Todo aparece con el mismo fundido al hacer scroll
- Frases vacías como "Lleva tu negocio al siguiente nivel"

Fotos: preferir las reales del negocio. Si faltan, dejar el hueco señalado o usar imágenes con licencia, sin hacerlas pasar por trabajos o clientes suyos. Tampoco inventar cifras, reseñas ni logotipos de clientes.

Lo bonito también tiene que funcionar:
- Contraste AA, foco visible y zonas táctiles de al menos 44 px
- Respetar `prefers-reduced-motion`, y que el contenido se vea aunque no carguen las animaciones
- Imágenes con tamaño definido y formato ligero; vídeo o 3D solo si no lastran el móvil
- Sin desplazamiento horizontal ni texto cortado, con la acción principal visible sin buscarla

## Entrega

Enseñar las capturas finales, resumir la dirección elegida en dos o tres frases y decir qué falta por aportar (fotos, logo, datos).
