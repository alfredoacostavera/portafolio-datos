# ¿En qué conviene gastar los 9,000 pesos de contingencia?

**Minuta de decisión al día hábil 14**. Una cadena de tiendas ficticia prepara su primer tablero de margen. El cierre se pactó para el día 26. Con las estimaciones de los responsables, la entrega se mueve al día 31.

El responsable de BI ofrece terminar el tablero un día antes por 3,000 MXN. La propuesta parece barata hasta revisar las dependencias. La conciliación necesita tanto el tablero como la integración de tiendas. El tablero estará en dos días y la integración en siete. Ganar un día en el primero deja intacta la fecha de salida.

| Opción | Fin previsto | Días de atraso | Costo al cierre si el resto se ejecuta a tarifa base |
|---|---:|---:|---:|
| Mantener el plan de trabajo actual | 31 | 5 | $213,000 |
| Acelerar el tablero | 31 | 5 | $216,000 |
| Asignar apoyo a integración | 28 | 2 | $222,000 |

**Recomendación al patrocinador.** Autorizar el apoyo solo si recuperar cada día vale al menos $3,000 MXN y Datos confirma que puede reducir de siete a cuatro días su trabajo pendiente. Incluso con ese apoyo hace falta negociar dos días de prórroga. Mantendría la conciliación y la prueba con usuarios.

## Qué se puede comprobar al corte

El presupuesto original es $195,000 MXN. Se programaron $117,000 de trabajo, se acreditaron $100,000 y se gastaron $118,000. El índice de desempeño de costo es 0.85 y el de avance es 0.85. El primero divide el valor ganado entre el costo real y el segundo lo divide entre el valor planeado. Para obtener los cinco días de retraso se recalculó la red de actividades.

Si continúa la ineficiencia acumulada, la estimación sube a **$230,100** (presupuesto dividido entre el índice de costo sin redondear). Este escenario alternativo sirve para dimensionar el riesgo. La tabla supone que el trabajo pendiente recupera la eficiencia prevista.

```mermaid
flowchart LR
A[Alcance] --> B[Mapa] --> D[Integración] --> F[Conciliación] --> G[Prueba] --> I[Capacitación] --> J[Despliegue]
A --> C[Prototipo] --> E[Tablero] --> F
E --> H[Manual] --> I
classDef crit fill:#fde5d2,stroke:#994512,color:#522601
class D,F,G,I,J crit
```

## Acuerdos que propondría

| Riesgo y señal | Responsable | Respuesta |
|---|---|---|
| Una tienda sigue sin entregar catálogo el día 15 | Datos | Escalar a Operaciones y ensayar la carga con la última versión validada. |
| La suma contable difiere de la carga en más de un centavo | Control | Detener el pase a pruebas y conciliar por tienda. |
| El apoyo no reduce el plazo al revisar el día 17 | Patrocinador | Congelar gasto adicional y comunicar una fecha revisada. |

El [plan de diez paquetes](plan.csv) supone equipos disponibles en paralelo, avance presupuestado uniforme y precedencias de fin a inicio. Los porcentajes de avance son supuestos de la simulación. Ejecuta `python control.py` aquí para regenerar [las alternativas](escenarios.csv). Referencia metodológica de [PMI sobre valor ganado](https://www.pmi.org/learning/library/monitoring-performance-against-baseline-10416).
