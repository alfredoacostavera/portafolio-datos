# El lunes en que el pronóstico se equivocó por 6,123 viajes

El 29 de octubre de 2012 el sistema de bicicletas de Washington registró **22 viajes**. El bosque aleatorio esperaba 6,145. La regla de repetir el lunes anterior habría dado 7,058. Los dos métodos fallaron justo cuando más habría servido una advertencia.

![Viajes previstos y observados](demanda.png)

## Cuántas bicicletas preparar para mañana

Para planificar la operación usaría el bosque como referencia y revisaría por separado las alertas de servicio y clima. El modelo estima viajes en toda la red. Para decidir cuántas bicicletas enviar a cada estación harían falta orígenes, destinos y disponibilidad por hora.

| Último trimestre de 2012 | Error absoluto medio diario | Error absoluto total / viajes |
|---|---:|---:|
| Mismo día de la semana anterior | 1,458 | 28.2 % |
| Bosque aleatorio | 953 | 18.4 % |

El entrenamiento termina el 30 de septiembre. Cada uno de los [92 pronósticos](pronostico.csv) utiliza el calendario y los viajes conocidos al cierre del día anterior. El modelo permanece fijo y las observaciones se actualizan diariamente. Excluí el clima observado del día que se quiere pronosticar y los conteos de usuarios registrados y ocasionales porque su suma revelaría el resultado.

Corre `python demanda.py` desde aquí. [H. Fanaee-T, Bike Sharing, UCI](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset), datos de Capital Bikeshare bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Se agregaron pronósticos diarios.
