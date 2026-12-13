PRAGMA foreign_keys = ON;
CREATE TABLE clientes (cliente TEXT PRIMARY KEY, estado TEXT NOT NULL);
CREATE TABLE pedidos (
  pedido TEXT PRIMARY KEY, cliente TEXT NOT NULL REFERENCES clientes,
  estatus TEXT NOT NULL, entrega TEXT, promesa TEXT
);
CREATE TABLE opiniones (
  fila INTEGER PRIMARY KEY, pedido TEXT NOT NULL REFERENCES pedidos,
  respuesta TEXT NOT NULL, nota INTEGER CHECK(nota BETWEEN 1 AND 5)
);
CREATE INDEX idx_opinion ON opiniones(pedido, respuesta DESC);
-- Si hay más de una encuesta se conserva la última respuesta por pedido.
CREATE VIEW servicio AS
WITH ordenadas AS (
 SELECT *, ROW_NUMBER() OVER (
   PARTITION BY pedido ORDER BY respuesta DESC, fila DESC
 ) AS posicion FROM opiniones
)
SELECT p.pedido, c.estado, o.nota,
       CAST(julianday(date(entrega))-julianday(date(promesa)) AS INTEGER) AS dias
FROM pedidos p JOIN clientes c USING(cliente)
LEFT JOIN ordenadas o ON p.pedido=o.pedido AND o.posicion=1
WHERE estatus='delivered' AND date(entrega) IS NOT NULL AND date(promesa) IS NOT NULL;
