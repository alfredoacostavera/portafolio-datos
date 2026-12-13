# ¿Hace falta más dinero o más tiempo del equipo?

**Dictamen para el comité de inversiones de una distribuidora ficticia.** Con $500,000 MXN y 80 jornadas aprobaría el inventario por sucursal y la reposición automática. Cuestan $395,000 y consumen 65 jornadas. El beneficio neto estimado en los primeros doce meses de operación es de $190,000.

Quedan $105,000 y 15 jornadas disponibles. El panel de consumo cuesta $90,000 y necesita 18 jornadas. Antes de pedir más dinero, intentaría liberar esas **tres jornadas**. El beneficio neto esperado subiría $36,000, siempre que el costo de liberarlas quede por debajo de ese importe.

| Presupuesto en MXN | Jornadas disponibles | Propuesta | Beneficio neto estimado |
|---:|---:|---|---:|
| $500,000 | 80 | Inventario y reposición | $190,000 |
| $550,000 | 80 | Inventario y reposición | $190,000 |
| $500,000 | 95 | Añadir el panel a la primera opción | $226,000 |
| $550,000 | 95 | Añadir gastos digitales a la primera opción | $265,000 |

## Criterio de selección

[Ocho proyectos](iniciativas.csv) dan 256 subconjuntos. Se descartan las combinaciones que rebasan el dinero o los días disponibles, además de las que dejan una dependencia sin financiar. El escenario base admite 38 opciones, incluida la posibilidad de no invertir. El orden maximiza ahorro anual menos desembolso inicial y desempata por menor inversión y después menor esfuerzo.

El resultado depende de que los ahorros se materialicen durante doce meses completos después de implantar la cartera. Los costos son supuestos del caso. El cálculo no descuenta flujos y trata los ahorros como aditivos. Antes de autorizar recursos pediría a Finanzas que descarte ahorros duplicados entre inventario y reposición.

Ejecuta `python cartera.py` para regenerar [todas las opciones](alternativas.csv). Para verificar el punto de cambio usa `python -c "from cartera import evaluar; print(evaluar(500,83)[0])"` en esta carpeta.
