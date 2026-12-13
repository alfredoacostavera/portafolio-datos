import csv
import sqlite3
from pathlib import Path
from io import TextIOWrapper
from urllib.request import urlretrieve
from zipfile import ZipFile

raiz = Path(__file__).resolve().parent
archivo = raiz / "olist.zip"
if not archivo.exists():
    urlretrieve("https://www.kaggle.com/api/v1/datasets/download/olistbr/brazilian-ecommerce", archivo)
db = sqlite3.connect(":memory:")
db.executescript((raiz / "modelo.sql").read_text(encoding="utf8"))
with ZipFile(archivo) as z:
    def leer(nombre):
        with TextIOWrapper(z.open("olist_" + nombre + "_dataset.csv"), encoding="utf8", newline="") as f:
            yield from csv.DictReader(f)

    db.executemany("INSERT INTO clientes VALUES (?,?)",
                   ((r["customer_id"],r["customer_state"]) for r in leer("customers")))
    db.executemany("INSERT INTO pedidos VALUES (?,?,?,?,?)",
                   ((r["order_id"],r["customer_id"],r["order_status"],
                     r["order_delivered_customer_date"],r["order_estimated_delivery_date"])
                    for r in leer("orders")))
    db.executemany("INSERT INTO opiniones VALUES (?,?,?,?)",
                   ((i,r["order_id"],r["review_answer_timestamp"],int(r["review_score"]))
                    for i,r in enumerate(leer("order_reviews"))))

assert not db.execute("PRAGMA foreign_key_check").fetchall()
total, unicos = db.execute("SELECT COUNT(*), COUNT(DISTINCT pedido) FROM servicio").fetchone()
assert total == unicos == 96470
print(total, db.execute("SELECT COUNT(*) FROM pedidos").fetchone())
consultas = (raiz / "analisis.sql").read_text(encoding="utf8").strip().rstrip(";").split(";")
for nombre, sql in zip(("plazos","estados"),consultas,strict=True):
    cursor = db.execute(sql)
    with (raiz / (nombre + ".csv")).open("w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(col[0] for col in cursor.description)
        writer.writerows(cursor)
    print((raiz / (nombre + ".csv")).read_text(encoding="utf8")[:260])
db.close()
