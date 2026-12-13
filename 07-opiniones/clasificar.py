"""Prueba de transferencia entre dominios. Cada origen se reserva una vez."""
import csv
from pathlib import Path
from urllib.request import urlretrieve
from zipfile import ZipFile
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, f1_score
from sklearn.pipeline import make_pipeline

base = Path(__file__).resolve().parent
archivo = base / "opiniones.zip"
if not archivo.exists():
    urlretrieve("https://archive.ics.uci.edu/static/public/331/sentiment+labelled+sentences.zip",archivo)
datos = []
with ZipFile(archivo) as z:
    for fuente in ("amazon_cells","imdb","yelp"):
        texto = z.read(f"sentiment labelled sentences/{fuente}_labelled.txt").decode("utf8")
        for linea in texto.strip().split("\n"):
            frase, valor = linea.rsplit("\t",1)
            datos.append((fuente, " ".join(frase.lower().split()), int(valor)))
d = pd.DataFrame(datos,columns=["fuente","texto","positivo"])
assert len(d)==3000
d = d[~d.texto.duplicated(keep=False)].copy()
with (base / "evaluacion.csv").open("w",encoding="utf8",newline="") as f:
    w = csv.writer(f,lineterminator="\n")
    w.writerow(["prueba","n","negativas_detectadas","negativas_omitidas","falsas_alertas","positivas_correctas","f1_negativa","f1_base_todas_negativas"])
    for fuente in d.fuente.unique():
        train = d[d.fuente!=fuente]
        test = d[d.fuente==fuente]
        assert set(train.texto).isdisjoint(test.texto)
        modelo = make_pipeline(TfidfVectorizer(ngram_range=(1,2),min_df=2),
                               LogisticRegression(C=2,max_iter=500))
        modelo.fit(train.texto,train.positivo)
        pred = modelo.predict(test.texto)
        matriz = confusion_matrix(test.positivo,pred,labels=[0,1])
        def f1(y):
            return round(f1_score(test.positivo,y,pos_label=0),4)
        w.writerow([fuente,len(test),*matriz.ravel(),f1(pred),f1([0]*len(test))])
print((base / "evaluacion.csv").read_text())

