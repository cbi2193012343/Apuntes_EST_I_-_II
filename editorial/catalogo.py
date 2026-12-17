"""Rutas y catálogo local utilizados por la verificación del libro."""

from pathlib import Path
import json


BOOK = Path(__file__).resolve().parents[1]
ROOT = BOOK.parent
SOURCES = json.loads((BOOK / "editorial/catalogo_fuentes.json").read_text(encoding="utf-8"))
SLUGS = [
    "01-introduccion-estadistica",
    "02-tipos-datos-medicion",
    "03-organizacion-datos",
    "04-representacion-grafica",
    "05-tendencia-central",
    "06-dispersion-variabilidad",
    "07-curva-normal",
    "08-probabilidad-basica",
    "09-muestras-poblaciones",
    "10-estimacion-estadistica",
    "11-prueba-hipotesis",
    "12-comparacion-medias",
    "13-puente-estadistica-ii",
]
