"""Pronóstico diario a un paso con información disponible al cierre anterior."""
from pathlib import Path
from urllib.request import urlretrieve
from zipfile import ZipFile
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

base = Path(__file__).resolve().parent
archivo = base / "bici.zip"
if not archivo.exists():
    urlretrieve("https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip",archivo)
with ZipFile(archivo) as z:
    d = pd.read_csv(z.open("day.csv"), parse_dates=["dteday"]).set_index("dteday").sort_index()
assert d.index.to_series().diff().dropna().eq(pd.Timedelta(days=1)).all()
x = d[["weekday","holiday","workingday","mnth"]].copy()
for dias in (1,7,14):
    x[f"anterior_{dias}"] = d.cnt.shift(dias)
x["media_previa"] = d.cnt.shift(1).rolling(7).mean()
x = x.dropna()
entrena = x.loc[:"2012-09-30"]
prueba = x.loc["2012-10-01":]
assert entrena.index.max() < prueba.index.min() and len(prueba)==92
modelo = RandomForestRegressor(n_estimators=250,min_samples_leaf=3,random_state=17)
modelo.fit(entrena,d.loc[entrena.index,"cnt"])
r = pd.DataFrame({"real":d.loc[prueba.index,"cnt"],"semana_previa":prueba.anterior_7.astype(int),
                  "bosque":modelo.predict(prueba).round().astype(int)})
r.to_csv(base / "pronostico.csv", lineterminator="\n")
error = r[["semana_previa","bosque"]].sub(r.real,axis=0).abs()
print(error.mean(),error.sum()/r.real.sum(),error.groupby(r.index.month).mean())
print(r.loc[error.bosque.nlargest(3).index])
