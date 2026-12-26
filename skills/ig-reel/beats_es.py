#!/usr/bin/env python3
"""beats_es.py - beats.py adaptado al español (mismo uso). El original no se toca."""
import re
import beats as b

b.WORD_RE = re.compile(r"[\w$€%'’-]+")
b.words = lambda t: b.WORD_RE.findall(re.sub(r"(?<=\d)[.,](?=\d)", "", t))
b.pretty = lambda t: t
b.CONCRETE_RE = re.compile(r"\b\d[\d,.]*|(?<!^)(?<![¿¡.!?]\s)(?<![¿¡])\b[A-ZÁÉÍÓÚÑ][a-záéíóúñü]{2,}\b", re.M)
b.STOPWORDS = set("el la los las un una unos unas y e o u pero si de del a al en para por con que qué esto esta este eso esa ese "
    "es son era eran ser tu tú tus yo mi me te se nos le les lo su sus más muy ya no sí como cuando porque hay ha he has está uno".split())
if __name__ == "__main__":
    b.main()
