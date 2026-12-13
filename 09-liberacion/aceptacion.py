"""Ensayo de aceptación de una carga diaria. Casos sintéticos."""
import csv
from pathlib import Path
from decimal import Decimal

base = Path(__file__).resolve().parent


def revisar(filas, control, tiendas, version):
    ids = [r[0] for r in filas]
    observadas = {r[1] for r in filas}
    suma = sum((Decimal(r[2]) for r in filas),Decimal(0))
    defectos = set()
    if len(ids) != len(set(ids)):
        defectos.add("R1")
    if observadas - tiendas:
        defectos.add("R2")
    if abs(suma - Decimal(control)) > Decimal("0.01"):
        defectos.add("R3")
    if version >= 2 and tiendas - observadas:
        defectos.add("R4")
    return defectos


lote = [(1,"N","12.30"),(2,"S","10.00")]
pruebas = [
    ("T01","Lote válido",lote,"22.30",set()),
    ("T02","ID repetido",lote+[(2,"S","3")],"25.30",{"R1"}),
    ("T03","Tienda desconocida",lote+[(3,"X","5")],"27.30",{"R2"}),
    ("T04","Diferencia de un centavo",lote,"22.31",set()),
    ("T05","Diferencia de dos centavos",lote,"22.32",{"R3"}),
    ("T06","Falta una tienda",lote[:1],"12.30",{"R4"}),
    ("T07","Carga vacía",[],"0",{"R4"}),
    ("T08","Faltante y desfase",lote[:1],"12.40",{"R3","R4"}),
]


def ejecutar():
    with (base / "evidencia.csv").open("w",encoding="utf8",newline="") as f:
        w = csv.writer(f,lineterminator="\n")
        w.writerow(["version","prueba","escenario","esperado","detectado","cumple"])
        for version in [1,2]:
            fallos = []
            for caso,nombre,datos,control,esperado in pruebas:
                real = revisar(datos,control,{"N","S"},version)
                if real != esperado:
                    fallos.append(caso)
                w.writerow([version,caso,nombre," ".join(sorted(esperado)) or "aceptar",
                            " ".join(sorted(real)) or "aceptar",int(real == esperado)])
            print(version,fallos)
            assert fallos == (["T06","T07","T08"] if version==1 else [])


if __name__ == "__main__":
    ejecutar()
