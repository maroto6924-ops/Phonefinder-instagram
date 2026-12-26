#!/usr/bin/env python3
"""humanize_es.py - humanize.py con el diccionario en español (mismo uso). El original no se toca."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
import humanize as h

h.load_lexicon.__defaults__ = (os.path.join(HERE, "slop_es.json"),)
h.LEX = os.path.join(HERE, "slop_es.json")
if __name__ == "__main__":
    h.main()
