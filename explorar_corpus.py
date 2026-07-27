"""Script exploratorio para inspeccionar Corpus-tagged.txt.

El archivo tiene formato tipo CoNLL: cada documento comienza con una
etiqueta <doc ...> y cada linea de texto trae 4 columnas separadas por
espacios: forma, lema, etiqueta POS (EAGLES) y synset de WordNet.
"""

import random
import re
from collections import Counter

RUTA = "Corpus-tagged.txt"


def cargar_documentos(ruta):
    documentos = []
    doc_actual = None
    with open(ruta, encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip("\r\n")
            if linea.startswith("<doc"):
                m = re.search(r'title="([^"]*)"', linea)
                doc_actual = {"titulo": m.group(1) if m else "?", "tokens": []}
                documentos.append(doc_actual)
            elif linea.startswith("</doc>") or not linea.strip():
                continue
            else:
                partes = linea.split()
                if len(partes) >= 3 and doc_actual is not None:
                    forma, lema, etiqueta = partes[0], partes[1], partes[2]
                    doc_actual["tokens"].append((forma, lema, etiqueta))
    return documentos


def main():
    documentos = cargar_documentos(RUTA)
    total_tokens = sum(len(d["tokens"]) for d in documentos)
    contador_etiquetas = Counter(
        tok[2] for d in documentos for tok in d["tokens"]
    )

    print(f"Documentos encontrados: {len(documentos)}")
    print(f"Tokens totales: {total_tokens}")
    print("Etiquetas POS mas frecuentes:")
    for etiqueta, cuenta in contador_etiquetas.most_common(5):
        print(f"  {etiqueta}: {cuenta}")

    doc_random = random.choice(documentos)
    print(f"\nDocumento aleatorio: {doc_random['titulo']!r}")
    muestra = doc_random["tokens"][:15]
    for forma, lema, etiqueta in muestra:
        print(f"  {forma:20} {lema:20} {etiqueta}")


if __name__ == "__main__":
    main()
