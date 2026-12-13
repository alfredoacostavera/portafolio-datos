-- El denominador de la tasa incluye solo los pedidos calificados.
WITH tramos AS (
 SELECT *, CASE WHEN dias<=0 THEN '0. A tiempo'
                WHEN dias<=3 THEN '1. De 1 a 3 días'
                WHEN dias<=7 THEN '2. De 4 a 7 días'
                ELSE '3. Más de 7 días' END AS plazo FROM servicio
)
SELECT plazo, COUNT(*) AS pedidos, COUNT(nota) AS calificados,
       SUM(nota<=2) AS bajas, ROUND(100.0*SUM(nota<=2)/COUNT(nota),2) AS pct_bajas
FROM tramos GROUP BY plazo ORDER BY plazo;

-- Una región con pocos pedidos puede tener una tasa extrema.
SELECT estado, COUNT(*) AS pedidos, SUM(dias>0) AS tardios,
       ROUND(100.0*SUM(dias>0)/COUNT(*),2) AS pct_tardios,
       SUM(CASE WHEN dias>0 AND nota<=2 THEN 1 ELSE 0 END) AS tardios_con_nota_baja
FROM servicio GROUP BY estado HAVING COUNT(*)>=500
ORDER BY tardios_con_nota_baja DESC, estado;
