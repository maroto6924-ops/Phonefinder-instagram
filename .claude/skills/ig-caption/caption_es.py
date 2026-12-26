#!/usr/bin/env python3
"""caption_es.py - caption.py adaptado al español (mismo uso). El original no se toca."""
import re
import caption as c

c.HASHTAG_RE = re.compile(r"(?:^|\s)(#\w+)")
c.LINK_RE = re.compile(r"https?://\S+|\bwww\.\S+|\b[a-z0-9-]+\.(?:com|co|io|net|org|ai|app|es)\b/?\S*", re.I)
c.CONCRETE_RE = re.compile(r"\b\d[\d,.]*|(?<!^)(?<![¿¡.!?]\s)(?<![¿¡])\b[A-ZÁÉÍÓÚÑ][a-záéíóúñü]{2,}\b", re.M)
c.ASKS = [(re.compile(p, re.I), n) for p, n in [
    (r"\b(?:comenta|escribe|pon)\b[^.!?\n]{0,25}(?:comentarios|palabra|[\"«“])|\bcomenta \w+", "comentar una palabra"),
    (r"\b(?:escríbeme|mándame|envíame|háblame)\b[^.!?\n]{0,20}(?:mensaje|privado|dm|md)?", "escribir por privado"),
    (r"\bgu[aá]rda(?:lo|la|te)?\b(?! en casa)", "guardar"),
    (r"\b(?:compárte(?:lo|la)|envíase(?:lo|la)|mánda(?:selo|sela))\b", "compartir"),
    (r"\b(?:sígueme|síguenos|sigue la cuenta)\b", "seguir"),
    (r"\benlace (?:en|de) (?:la |mi |nuestra )?(?:bio|biografía|perfil)\b", "enlace de la bio"),
    (r"\bdesliza\b", "deslizar"),
    (r"\b(?:apúntate|regístrate|deja tu correo)\b(?![^.!?\n]*enlace)", "apuntarse"),
    (r"\b(?:cuéntame|cuéntanos|dime|dinos|cuál (?:es|te|prefieres))\b", "responder a una pregunta")]]
c.FILLER_TAGS |= {"#viral", "#parati", "#fyp", "#explorar", "#tendencia", "#sigueme", "#sígueme", "#amor", "#españa", "#instaespaña"}
if __name__ == "__main__":
    c.main()
