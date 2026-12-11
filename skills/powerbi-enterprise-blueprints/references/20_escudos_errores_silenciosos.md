# Escudo Integral de 20 Errores Críticos Silenciosos en Power BI (DAX, VertiPaq, Power Query & UX/Fabric)

Checklist técnico obligatorio para prevenir y auditar en **Etapa 7 (Auditoría Blindada)** fallas que **no muestran error en pantalla** pero alteran los resultados o colapsan la memoria RAM.

---

## Capa 1 — Origen y Power Query (M)
1. **Case-Insensitivity (Power Query vs VertiPaq):** Power Query distingue `"ABC-1"` de `"abc-1"`, pero VertiPaq es insensible a mayúsculas y rompe relaciones `1:*`. *Corrección:* aplicar `Text.Upper(Text.Trim(...))` antes de deduplicar claves.
2. **Fechas con Hora Oculta (`DateTime` vs `Date`):** Una columna con hora oculta no hace match con `Dim_Calendario[Fecha]` (`00:00:00`) y manda registros a `(Blank)`. *Corrección:* convertir a `Date` puro y separar `Hora` en `Dim_Hora`.
3. **Tipos Flotantes (`Double`) en Dinero:** IEEE-754 genera imprecisiones (`0.1 + 0.2 = 0.30000000000000004`) que rompen cuadres contables. *Corrección:* usar estrictamente **`Fixed Decimal (Currency)`**.
4. **Query Folding Roto / Predicados No-SARGable:** Aplicar funciones sobre fechas en SQL (`YEAR(Fecha) = 2026`) o pasos mal ordenados en M obliga a escanear tablas enteras. *Corrección:* filtrar/seleccionar primero, usar rangos de fecha y verificar *View Native Query*.
5. **Integridad Referencial Rota (Fila `(Blank)` Fantasma):** Claves huérfanas en `Fact_*` generan una fila `(Blank)` que distorsiona `COUNTROWS`, `DISTINCTCOUNT` y porcentajes. *Corrección:* mapear huérfanos a clave `-1 ("Sin Asignar")` en origen/Power Query y auditar 0 `(Blank)`.

## Capa 2 — Modelo Semántico y VertiPaq (TMDL)
6. **Double Counting (Cabecera vs Detalle) y Granularidades Mezcladas:** Repetir fletes de cabecera o presupuestos mensuales sobre líneas de detalle multiplica importes silenciosamente. *Corrección:* separar `Fact_*` por granularidad y controlar visualización con `ISINSCOPE()`.
7. **Falta de `Mark as Date Table` (sobre todo con `DateKey` entero):** Desactiva el `REMOVEFILTERS` automático en `DATESYTD`/`SAMEPERIODLASTYEAR`, devolviendo `BLANK()` o resultados incorrectos. *Corrección:* marcar oficialmente `Dim_Calendario` o usar *Calendar-Based Time Intelligence*.
8. **Auto Date/Time Activo y Alta Cardinalidad:** Infla VertiPaq creando tablas ocultas por cada campo de fecha y almacenando GUIDs o timestamps con milisegundos sin compresión. *Corrección:* desactivar *Auto Date/Time* y purgar columnas de alta cardinalidad no usadas.
9. **TMDL con UTF-8 BOM o Sintaxis Multilínea Inválida:** El BOM (`0xEF 0xBB 0xBF`) provoca error fatal en Analysis Services. *Corrección:* UTF-8 puro sin BOM y delimitador exacto de triple backtick (```` ``` ````) validado con `audit_pbir_typography_and_tmdl.py`.
10. **Direct Lake Fallback Silencioso a DirectQuery *(Modo C)*:** Columnas calculadas complejas o vistas no soportadas degradan 10× el rendimiento sin avisar. *Corrección:* validar en DAX Studio (`Server Timings`) que resuelva en `VertiPaq SE`.

## Capa 3 — DAX y Formula Engine
11. **Transición de Contexto Accidental (`CALCULATE` dentro de `SUMX` / columnas calculadas):** Invocar medidas dentro de iteradores sobre tablas grandes sin clave única multiplica duplicados y colapsa la RAM/CPU. *Corrección:* evitar iterar medidas sobre tablas de hechos grandes; agregar primero por clave única o materializar en origen.
12. **Trampa de `USERELATIONSHIP` + `CROSSFILTER`:** Activar una relación inactiva desactiva la relación principal y puede cortar la propagación de filtros o crear ambigüedad. *Corrección:* relaciones permanentes siempre `1:*` unidireccionales; usar `CROSSFILTER(..., Both/None)` quirúrgicamente dentro de medidas puntuales y probar con filtros combinados.
13. **`CALCULATE` Sobrescribiendo Slicers del Usuario:** Un filtro simple `Dim[Cat] = "A"` borra la selección del slicer o fila de matriz. *Corrección:* envolver con `KEEPFILTERS(Dim[Cat] = "A")` salvo sobrescritura intencional.
14. **Filtrar Tablas Enteras en `CALCULATE` (`FILTER(Fact_*, ...)`):** Provoca *Table Expansion* en memoria y resultados inesperados. *Corrección:* filtrar siempre columnas específicas (`FILTER(ALL(Fact[Col]), ...)` o predicados booleanos de columna).
15. **Explosión *Dense vs Sparse* por `+ 0` o `COALESCE(..., 0)`:** Forzar `0` en matrices con múltiples dimensiones materializa millones de combinaciones vacías hasta crashear (*"Visual has exceeded the available resources"*). *Corrección:* mantener `BLANK()` cuando no haya actividad real en el contexto.
16. **Totales de Matriz No Aditivos que "No Suman":** Medidas con `IF` o ratios dan bien por fila pero mal en la línea Total. *Corrección:* usar `SUMX(VALUES(Dim[Clave]), [Medida])` cuando el negocio exija aditividad exacta.
17. **Períodos Incompletos en YoY / MoM (Manzanas con Naranjas):** Comparar 10 días del mes en curso contra 31 días del año pasado. *Corrección:* limitar el denominador temporal a la última fecha real con datos (**lógica *To-Date* dinámica**).
18. **Suma Errónea de Métricas Semi-Aditivas (Stock, Saldos, Headcount, MRR, Cartera):** Sumar fotos mensuales multiplica el valor × cantidad de meses. *Corrección:* usar `LASTNONBLANK` / `LASTDATE` / `CLOSINGBALANCEMONTH` o patrón *Events in Progress*.
19. **`Sort By Column` Olvidada en `REMOVEFILTERS` + Bug de `SUMMARIZE`:** Quitar el filtro solo de `MesNombre` sin incluir `MesNum` deja el filtro activo en secreto; calcular expresiones dentro de `SUMMARIZE` produce resultados erróneos. *Corrección:* `REMOVEFILTERS(Dim[MesNombre], Dim[MesNum])` y usar `ADDCOLUMNS(SUMMARIZE(...), ...)` o `SUMMARIZECOLUMNS`.
20. **Precedencia de Calculation Groups + Bookmarks (`Data`) + RLS:** Un Calculation Group puede pisar porcentajes o tarjetas SVG; un Bookmark con `Data` activado borra silenciosamente los filtros del usuario; `ALL()` mal probado puede chocar con RLS. *Corrección:* proteger con `NOT ISSELECTEDMEASURE(...)`, desactivar `Data` en Bookmarks de UI y validar cada rol RLS con *View As Role*.
