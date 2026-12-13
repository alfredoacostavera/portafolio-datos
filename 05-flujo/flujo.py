"""Estimación por remuestreo de semanas completas, con validación temporal."""
import csv
import random
from pathlib import Path
from datetime import date, datetime
from statistics import median
from math import ceil

BASE = Path(__file__).resolve().parent
INICIO = date(2025, 1, 6)
with (BASE / "cierres.csv").open(encoding="utf8") as f:
    filas = list(csv.DictReader(f))
assert len(filas) == len({p["numero"] for p in filas}) == 215
semanas = [0] * 16
edades = []
for p in filas:
    cierre = datetime.fromisoformat(p["cierre"])
    i = (cierre.date() - INICIO).days // 7
    assert 0 <= i < len(semanas)
    if p["motivo"] == "completed":
        semanas[i] += 1
        edad = (cierre - datetime.fromisoformat(p["apertura"])).total_seconds()/86400
        assert edad >= 0
        edades.append(edad)


def estimar(historia, objetivo, horizonte=4):
    rng = random.Random(2025)
    totales = sorted(sum(rng.choices(historia, k=horizonte)) for _ in range(20000))
    # Mayor cantidad alcanzada en por lo menos el 85 % de las simulaciones.
    return (totales[len(totales) * 15 // 100], median(totales),
            round(sum(n >= objetivo for n in totales)/len(totales), 4))


print(semanas, sum(semanas), median(edades), sorted(edades)[ceil(.85*len(edades))-1])
with (BASE / "capacidad.csv").open("w", newline="", encoding="utf8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["semanas_base","meta","piso_85","mediana","probabilidad","observado"])
    for n in (12, 16):
        for meta in (40, 50, 60):
            w.writerow([n, meta, *estimar(semanas[:n],meta), sum(semanas[12:]) if n==12 else ""])
print((BASE / "capacidad.csv").read_text())
