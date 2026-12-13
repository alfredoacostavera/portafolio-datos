"""Selección exhaustiva con restricciones de gasto, personal y precedencia."""
import csv
from pathlib import Path
from itertools import combinations

base = Path(__file__).resolve().parent
with (base / "iniciativas.csv").open(encoding="utf8") as f:
    proyectos = {p["id"]:p for p in csv.DictReader(f)}


def evaluar(tope, jornadas):
    opciones = []
    for n in range(len(proyectos)+1):
        for ids in combinations(proyectos,n):
            if any(proyectos[i]["requiere"] and proyectos[i]["requiere"] not in ids for i in ids):
                continue
            def suma(campo):
                return sum(int(proyectos[i][campo]) for i in ids)
            costo = suma("costo_miles_mxn")
            dias = suma("jornadas")
            if costo <= tope and dias <= jornadas:
                ahorro = suma("ahorro_anual_miles_mxn")
                opciones.append(("".join(ids),costo,dias,ahorro,ahorro-costo))
    return sorted(opciones,key=lambda r:(-r[4],r[1],r[2],r[0]))


if __name__ == "__main__":
    with (base / "alternativas.csv").open("w",newline="",encoding="utf8") as f:
        w = csv.writer(f,lineterminator="\n")
        w.writerow(["tope_miles","capacidad","orden","seleccion","costo_miles","jornadas","ahorro_miles","neto_miles"])
        for tope, dias in [(500,80),(550,80),(500,95),(550,95),(600,110)]:
            opciones = evaluar(tope,dias)
            print(tope,dias,len(opciones),opciones[:2])
            for i,r in enumerate(opciones,1):
                w.writerow([tope,dias,i,*r])
