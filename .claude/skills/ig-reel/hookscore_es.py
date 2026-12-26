#!/usr/bin/env python3
"""hookscore_es.py - hookscore.py adaptado al español (mismo uso y mismas cinco notas).

Copia adaptada: el original no se toca. Las listas de palabras son una traducción
razonada, no se han validado con datos de reels en español. Sirve para descartar
ganchos flojos, no para predecir visitas.
"""
import re
import hookscore as h

h.WORD_RE = re.compile(r"[\w$€%'’-]+")
h.words = lambda t: h.WORD_RE.findall(re.sub(r"(?<=\d)[.,](?=\d)", "", t))
h.NUMBER_RE = re.compile(
    r"\d[\d.,]*\s?(?:€|\$|%|euros?\b|años?\b|meses\b|mes\b|días?\b|horas?\b|minutos?\b|segundos?\b|semanas?\b|veces\b)?", re.I)
h.PROPER_RE = re.compile(r"(?<!^)(?<![¿¡.!?]\s)(?<![¿¡])\b[A-ZÁÉÍÓÚÑ][a-záéíóúñü]{2,}\b")
h.SPOKEN_NUMBERS = set("cero dos tres cuatro cinco seis siete ocho nueve diez once doce quince veinte treinta cuarenta "
    "cincuenta sesenta setenta ochenta noventa cien ciento doscientos quinientos mil miles millón millones docena "
    "mitad medio media doble triple siglo siglos".split())
h.MONEY_WORDS = set("euro euros pavos céntimos dinero sueldo precio alquiler ingresos beneficio millonario pesetas duros".split())
h.STAKES = set("no nunca jamás nadie nada mal error errores perdí perder pierdes perdiendo perdió cuesta costó costaba coste "
    "vale valen valer valía valor roto rompió falla falló fallo fracaso dejé deja dejar tires tirar tirado tiré tiraste tiró tiran basura "
    "borré borra mató mata reemplaza sustituye gratis pagué pagó pagaron pagas cobré cobran ahorré prohibido ilegal peor odio "
    "malgasté estafa timo mentira mintió verdad secreto secretos oculto oculta escondido escondida robó robado antes hasta pero salvo excepto "
    "problema riesgo peligro cuidado arrepiento ojalá deberías debería todavía aún ya solo sólo sin único última último olvidado olvidada "
    "raro rara caro cara barato sabes sabías sabe".split())
h.WEAK_OPENERS = ["bueno", "vale", "hola", "buenas", "ey", "chicos", "chicas", "gente", "bienvenidos", "bienvenidas", "hoy",
    "básicamente", "sinceramente", "mira", "oye", "pues", "a ver", "quería", "quiero", "uno de", "una de", "en este", "en esta",
    "lo que", "hay", "esto es", "este es", "esta es", "como", "cuando se", "muchas veces", "mucha gente"]
h.IMPERATIVES = set("para deja roba copia borra prueba mira lee guarda usa haz construye escribe envía manda coge empieza nunca "
    "siempre pon revisa comprueba busca abre saca pregunta no".split())
h.DEALBREAKERS = [
    (re.compile(r"(?i)^\W*(?:deja de hacer scroll|para de (?:hacer )?scroll|no (?:hagas scroll|deslices)|espera)"),
     "Pide atención en vez de ganársela. Abre con el dato."),
    (re.compile(r"(?i)\b(?:en (?:este|el) (?:v[ií]deo|reel)(?: de hoy)?|(?:hoy )?(?:os|te) (?:voy a|vengo a) (?:enseñar|contar|hablar|explicar))\b"),
     "Preámbulo de vídeo. Bórralo y empieza por lo que importa."),
    (re.compile(r"(?i)^\W*(?:hola|buenas|hey|ey|qué tal|bienvenid[oa]s)\b"), "Saludo. Nadie ha venido a que le saluden."),
    (h.HASHTAG_RE, "Hashtag en el gancho. Van al final de la descripción."),
    (h.EMOJI_RE, "Emoji en el gancho. En pantalla no caben las dos cosas."),
]
_stakes = h.check_stakes


def check_stakes(text):
    return _stakes(re.sub(r"(\d[\d.,]*)\s?(?:€|euros?\b)", r"$\1", text))


# Verbos en segunda persona frecuentes en ganchos; "tú" casi siempre se omite.
TU = re.compile(r"\b(?:tú|tu|tus|te|ti|contigo|tuy[oa]s?|vuestr[oa]s?|tienes|tenías|sabes|sabías|puedes|quieres|haces|vas|crees|"
                r"necesitas|deberías|estás|eres|has|vendes|compras|pagas|pierdes|guardas|buscas|encuentras|conoces|recuerdas)\b", re.I)
YO = re.compile(r"\b(?:yo|me|mi|mis|mí|mío|mía|nos|nuestr[oa]s?|nosotros|he|hemos|tengo|soy)\b|\b\w+(?:é|í|amos|imos)\b", re.I)


def check_address(text):
    w = [x.lower() for x in h.words(text)]
    if TU.search(text) or re.search(r"(?i)^\W*no \w+(?:es|as)\b", text):
        return 100.0, "le habla a quien mira"
    if w and w[0] in h.IMPERATIVES:
        return 90.0, f'empieza con una orden ("{w[0]}")'
    if YO.search(text):
        return 70.0, "primera persona, no nombra a quien mira"
    return 35.0, "tercera persona, no le habla a nadie"


h.check_stakes, h.check_address = check_stakes, check_address
run = h.run
if __name__ == "__main__":
    h.main()
