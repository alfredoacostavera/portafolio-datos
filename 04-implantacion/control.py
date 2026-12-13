"""Seguimiento al cierre del día hábil 14. Importes en MXN."""
from pathlib import Path
import csv

BASE = Path(__file__).resolve().parent
CORTE = 14
with (BASE / "plan.csv").open(encoding="utf8") as f:
    paquetes = list(csv.DictReader(f))
assert len({p["id"] for p in paquetes}) == len(paquetes)


def programar(restante=False, ajustes=None):
    """Red fin a inicio, sin desfase. Entrada en orden topológico."""
    fin, camino, inicio = {}, {}, {}
    ajustes = ajustes or {}
    for p in paquetes:
        k = p["id"]
        dias = int(p["dias_restantes" if restante else "dias_base"]) + ajustes.get(k, 0)
        assert dias >= 0
        deps = p["depende"].split()
        ultimo = max(deps, key=fin.get, default=None)
        inicio[k] = fin.get(ultimo, 0)
        fin[k] = inicio[k] + dias
        camino[k] = camino.get(ultimo, []) + ([k] if dias else [])
    final = max(fin, key=fin.get)
    return inicio, fin, camino[final]


def calcular():
    inicio, fin, ruta = programar()
    bac = pv = ev = ac = 0
    for p in paquetes:
        k, monto = p["id"], int(p["presupuesto_mxn"])
        previsto = min(1, max(0, (CORTE - inicio[k]) / int(p["dias_base"])))
        avance = float(p["avance"])
        assert 0 <= avance <= 1 and (avance == 1) == (int(p["dias_restantes"]) == 0)
        bac += monto
        pv += monto * previsto
        ev += monto * avance
        ac += int(p["costo_mxn"])
    print("Ruta base", ruta, "duración", max(fin.values()))
    print("BAC, PV, EV, AC", bac, pv, ev, ac)
    if not ev or not ac or not pv:
        raise ValueError("El corte requiere avance, gasto y trabajo previsto positivos")
    print("CPI, SPI, EAC", ev/ac, ev/pv, bac*ac/ev)
    print("Desviación de costo y de avance", ev-ac, ev-pv)
    resultados = []
    for nombre, cambio, extra in [
        ("Sin intervención", {}, 0),
        ("Acelerar tablero", {"E": -1}, 3000),
        ("Apoyar integración", {"D": -3}, 9000),
    ]:
        _, cierre, pendiente = programar(True, cambio)
        dia = CORTE + max(cierre.values())
        resultados.append([nombre, dia, dia-max(fin.values()), extra,
                           round(ac + bac - ev + extra, 2), "-".join(pendiente)])
    with (BASE / "escenarios.csv").open("w", newline="", encoding="utf8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["opcion","dia_fin","retraso_dias","extra_mxn","costo_final_mxn","ruta_pendiente"])
        w.writerows(resultados)
    print(resultados)


if __name__ == "__main__":
    calcular()
