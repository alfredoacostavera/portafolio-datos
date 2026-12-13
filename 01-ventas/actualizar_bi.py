"""Actualiza el CSV incluido en Power Query y arma la descarga del proyecto."""
import base64
import csv
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

base = Path(__file__).resolve().parent
proyecto = base / 'power-bi'
archivo = proyecto / 'Ventas.SemanticModel/model.bim'
csv_path = base / 'mensual.csv'
with csv_path.open(encoding='utf-8-sig') as f:
    entradas = list(csv.DictReader(f))

periodos = {f'{y}-{m:02d}' for y in (2022, 2023) for m in range(1, 10)}
categorias = {'Art & Crafts', 'Electronics', 'Games', 'Sports & Outdoors', 'Toys'}
pares = {(r['mes'], r['categoria']) for r in entradas}
if len(pares) != len(entradas) or pares != {(m, c) for m in periodos for c in categorias}:
    raise ValueError('Se esperan los nueve meses y las cinco categorías de cada año sin duplicados.')

modelo = json.loads(archivo.read_text(encoding='utf8'))
plantilla = (base / 'consulta.pq').read_text(encoding='utf8')
contenido = base64.b64encode(csv_path.read_bytes()).decode('ascii')
consulta = plantilla.replace('CSV_BASE64', contenido).splitlines()
modelo['model']['tables'][0]['partitions'][0]['source']['expression'] = consulta
archivo.write_text(json.dumps(modelo, ensure_ascii=False, indent=2)+'\n', encoding='utf8', newline='\n')

with ZipFile(base / 'Ventas-Power-BI.zip','w',compression=ZIP_DEFLATED) as z:
    for p in sorted(proyecto.rglob('*')):
        if p.is_file() and not any(parte.startswith('.') for parte in p.relative_to(proyecto).parts):
            z.write(p, p.relative_to(proyecto).as_posix())
    z.write(base / 'POWER-BI.md','LEEME.md')
print('Archivo generado con',len(entradas),'filas de ventas.')
