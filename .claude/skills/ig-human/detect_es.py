#!/usr/bin/env python3
"""detect_es.py - detect.py adaptado al español (mismo uso). El original no se toca.

En español no hay contracciones, así que VOICE mide solo la persona (yo, tú) y las
estructuras típicas. Es una orientación, no un detector de IA validado.
"""
import os
import re
import detect as d

HERE = os.path.dirname(os.path.abspath(__file__))
d.LEX = os.path.join(HERE, "slop_es.json")
d.WORD_RE = re.compile(r"[^\W\d_]+")
d.NUMBERS = re.compile(r"\b\d[\d,.]*\s?[%€]?")
d.PROPER = re.compile(r"(?<![.!?]\s)(?<![¿¡])(?<!^)\b[A-ZÁÉÍÓÚÑ][a-záéíóúñü]{2,}\b", re.M)
PERSONA = re.compile(r"\b(?:yo|me|mi|mis|mí|conmigo|nos|nuestr[oa]s?|tú|tu|tus|te|ti|contigo|tuy[oa]s?|os|vuestr[oa]s?|"
                     r"tengo|soy|estoy|he|hemos|quiero|sé|creo|tienes|eres|estás|has|puedes|sabes|quieres|haces|vas)\b", re.I)


def check_voice(text, lex):
    w = d.words(text)
    if len(w) < 25:
        return 50.0, "demasiado corto para juzgar"
    person = len(PERSONA.findall(text)) * 100 / len(w)
    names = [s["id"] for s in lex["structures"] for _ in re.findall(s["regex"], text, re.M)]
    score = d.scale(person, human=6.0, machine=0.5) * 0.6 + d.clamp(100 - len(names) * 22) * 0.4
    return d.clamp(score), f"{person:.1f} marcas de persona por 100 palabras, {len(names)} estructura(s) de IA" + (
        " [" + ", ".join(names[:4]) + "]" if names else "")


d.check_voice = check_voice
if __name__ == "__main__":
    d.main()
