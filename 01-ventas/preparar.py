"""Agrega ventas por mes y categoría con importes en centavos."""
from pathlib import Path
from zipfile import ZipFile
from urllib.request import urlretrieve
import pandas as pd

BASE = Path(__file__).resolve().parent
archivo = BASE / "maven.zip"
if not archivo.exists():
    urlretrieve("https://maven-datasets.s3.amazonaws.com/Maven+Toys/Maven+Toys.zip", archivo)
with ZipFile(archivo) as z:
    def leer(tabla):
        return pd.read_csv(z.open(f"Maven Toys Data/{tabla}.csv"), encoding="latin1")
    ventas, productos, tiendas = map(leer, ("sales", "products", "stores"))

assert ventas.Sale_ID.is_unique and ventas.Units.gt(0).all()
assert ventas.Store_ID.isin(tiendas.Store_ID).all() and tiendas.Store_ID.is_unique
d = ventas.merge(productos, on="Product_ID", how="left", validate="m:1")
assert not d.isna().any().any()
for destino, campo in [("venta", "Product_Price"), ("costo", "Product_Cost")]:
    precio = d[campo].str.strip().str.removeprefix("$")
    assert precio.str.fullmatch(r"\d+\.\d{2}").all()
    d[destino] = d.Units * precio.str.replace(".", "", regex=False).astype(int)
d["mes"] = pd.to_datetime(d.Date).dt.to_period("M")
print(len(d), d.mes.min(), d.mes.max(), d.Store_ID.nunique())
# El último trimestre de 2023 no forma parte del corte comparable.
d = d[d.mes.dt.month <= 9]
m = d.groupby(["mes", "Product_Category"])[["Units", "venta", "costo"]].sum().reset_index()
assert len(m) == 90 and m.venta.sum() == d.venta.sum()
m[["venta","costo"]] = m[["venta","costo"]] / 100
m.columns = ["mes","categoria","unidades","ventas_usd","costo_usd"]
m.to_csv(BASE / "mensual.csv", index=False, float_format="%.2f", lineterminator="\n")
m["utilidad"] = m.ventas_usd - m.costo_usd
print(m.groupby([m.mes.dt.year,"categoria"]).sum(numeric_only=True))
print(m.groupby(m.mes.dt.year).sum(numeric_only=True).round(2))
