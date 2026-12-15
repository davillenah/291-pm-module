# Introducción

Este documento presenta el cronograma de @@ACTIVITIES@@ actividades por el método del camino crítico, la curva S de avance financiero y físico, y las horas-hombre por disciplina.

# Datos de diseño

Cada actividad se declara con su disciplina, su duración en días hábiles, sus predecesoras con su desfase, su costo en @@CURRENCY@@ y sus horas-hombre (@@SOURCE@@). La curva S se calcula en períodos de @@PERIOD@@ días.

# Metodología general de cálculo

Con vínculos fin-comienzo, la pasada hacia adelante da las fechas tempranas y la pasada hacia atrás, desde el fin del proyecto, las tardías:

$$ES_j = \max_i \left(EF_i + d_{ij}\right) \qquad EF_j = ES_j + D_j \qquad LF_i = \min_j \left(LS_j - d_{ij}\right) \qquad LS_i = LF_i - D_i$$

La holgura total es $HT = LS - ES$; las actividades con holgura nula forman el camino crítico.

Donde:

- $D$: duración de la actividad, en días hábiles.
- $d_{ij}$: desfase del vínculo entre la predecesora $i$ y la sucesora $j$, en días.
- $ES$, $EF$, $LS$, $LF$: inicio y fin tempranos y tardíos.

El costo y las horas-hombre de cada actividad se reparten en forma uniforme entre su inicio y su fin tempranos; su suma acumulada en cada período da la curva S.

# Desarrollo del cálculo

@@TABLE@@

## Curva S

@@CURVE@@

## Horas-hombre por disciplina

@@HOURS@@

# Resultados

El proyecto dura @@DURATION@@ días hábiles. El camino crítico es @@CRITICAL@@. El costo total es de @@TOTAL_COST@@ @@CURRENCY@@ y las horas-hombre suman @@TOTAL_HOURS@@.

# Conclusiones

@@OPEN_MATTERS@@

# Referencias

- Método del camino crítico (CPM) con vínculos fin-comienzo.
- Actividades, duraciones, costos y horas-hombre declarados por el proyecto, con su fuente.

# Anexos

## Anexo A - Datos de entrada

Los datos de entrada son las actividades con su disciplina, duración, predecesoras, costo y horas-hombre, la moneda y el período de la curva S.
