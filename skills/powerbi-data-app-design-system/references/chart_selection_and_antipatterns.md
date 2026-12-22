# Matriz de Selección de Gráficos, Estética Data App y Antipatrones Prohibidos

## 1. Matriz de Decisión Automática (Pregunta de Negocio ➔ Visual Óptimo)

La IA **elige automáticamente** el visual más efectivo según la naturaleza del dato y aplica siempre el estilo limpio del Arquetipo activo:

| Pregunta de Negocio / Tipo de Dato | Visual Elegido por Defecto (100% Nativo + DAX SVG) | Reglas de Limpieza Visual Obligatorias |
| :--- | :--- | :--- |
| **KPI Principal + Tendencia + Δ% Meta/YoY** | **New Card Visual (`cardVisual`)** con Reference Labels + Sparkline/Accent Bar | Valor `32–40 pt` compacto (`$4.2M`), etiqueta `13–14 pt`, delta con `▲`/`▼` semántico, cero `...` truncados. |
| **Evolución temporal continua (1 serie)** | **Area Chart (`areaChart`)** con relleno degradado sutil | Línea `2.5–3 px`, área con opacidad baja, destacar punto final o Min/Max, eje Y simplificado, cuadrículas casi invisibles (`15%` opacidad). |
| **Comparación Real vs Presupuesto / Año Anterior** | **Clustered Column (`clusteredColumnChart`)** estilo IBCS o **Combo** | Actual en **color primario oscuro**, PY/Meta en **gris neutro** (`#CBD5E1` en Light / `#334155` en Dark). Incluir fila o línea de Δ%. |
| **Ranking / Top N / Categorías (>4 ítems)** | **Clustered Bar Chart horizontal (`clusteredBarChart`)** | Ordenado descendente; **Data Labels activadas** y **Eje X oculto**; resaltar Top 1 (o ítem crítico) en color primario y el resto en tono suave/neutro. |
| **Composición simple (2 a 4 categorías máx.)** | **Donut Chart (`donutChart`)** con anillo delgado (`60–68%` radio interno) | Total KPI centrado (overlay o subtítulo), leyenda ordenada con `%` visible, **PROHIBIDO si hay más de 4 categorías**. |
| **Distribución 100% (Encuestas / Estados / Satisfacción)** | **100% Stacked Bar Chart (`hundredPercentStackedBarChart`)** | Escala monocromática secuencial (Gris claro ➔ Color primario oscuro), etiquetas directas dentro de cada segmento. |
| **Estacionalidad 2D (Categoría × Mes / Área × Nivel)** | **Matrix Heatmap (`pivotTable`)** | Formato condicional por escala de color monocromática del Arquetipo + texto blanco automático en celdas oscuras para mantener contraste WCAG `>= 4.5:1`. |
| **Comparar 6 a 9 segmentos a la vez sin espagueti** | **Small Multiples nativo** (en `lineChart` o `clusteredColumnChart`) | Rejilla 2×3 o 3×3, títulos limpios por panel, mismo eje Y para comparación honesta (o independiente solo si se aclara explícitamente). |
| **Relación entre 2 métricas (ej. Ventas vs Margen %)** | **Scatter Chart (`scatterChart`)** con líneas de promedio | Etiquetas directas en burbujas, tamaño opcional por 3ra métrica, líneas punteadas de cuadrante promedio. |
| **Detalle operativo / Directorio / Alertas** | **Table (`tableEx`) + DAX Micro-SVG (`ImageUrl`)** | Avatares circulares, Status Pills (`On Time` / `At Risk`), barras de datos inline, `rowPadding >= 6`, números alineados a la derecha. |
| **Análisis Geográfico (solo si hay País/Estado/Ciudad)** | **Azure Map / Filled Map** en paleta monocromática | Fondo neutro oscuro/claro según Arquetipo, sin etiquetas ruidosas de calles, acompañado de tabla ranking lateral con barras inline. |
| **Filtros y Cambio de Métricas/Períodos** | **New Button Slicer (`advancedSlicerVisual`)** en pills + **Field Parameters** | Sin listas largas con checkboxes grises feos en la cabecera; filtros secundarios en barra lateral o panel colapsable con botón **Limpiar Filtros**. |

---

## 1.5. Árbol de Decisión Automático por Perfil Real y Cardinalidad del Dato

Un arquetipo nunca se aplica de forma rígida si los datos reales no acompañan. Antes de asignar un visual a cada slot del chasis, la IA evalúa automáticamente estas 5 reglas sobre el dataset real:

| Dimensión del Dataset Real | Condición Detectada en Etapa 0 | Decisión Automática de Visual (Override Inteligente) |
| :--- | :--- | :--- |
| **Cardinalidad de Categoría** | `2 a 4` valores únicos | **Donut Chart** minimalista con KPI central y `%`. |
| **Cardinalidad de Categoría** | `5 a 10` valores únicos | **Barras horizontales** ordenadas descendentemente (eje X oculto + etiquetas directas). |
| **Cardinalidad de Categoría** | `> 10` valores únicos | **Top 8 / Top 10** en barras horizontales o **Tabla con Barra Inline DAX SVG** + buscador. *(Nunca Donut ni barras diminutas ilegibles).* |
| **Profundidad Temporal** | `≥ 6` períodos (meses/semanas/días) | **Area Chart** suave + **Sparklines** en KPIs. |
| **Profundidad Temporal** | `2 a 5` períodos | **Clustered Column Chart** vertical (con etiqueta directa). *(Evita líneas de 2 puntos sin forma).* |
| **Profundidad Temporal** | `1` solo período (foto estática) | **Elimina el gráfico de tendencia** y usa el slot principal para **Real vs Meta (Bullet/IBCS)** o **Desglose por Segmento**. |
| **Datos Geográficos** | Sin columna País / Estado / Ciudad válida | **Sustituye el slot de Mapa** por **Scatter Plot (2 métricas)** o **Matriz Heatmap 2D**. |
| **Cantidad de KPIs Reales** | `3`, `4`, `5` o `6` KPIs con sentido de negocio | Ejecuta `generate_data_app_chassis.py --kpi-count <N>` para generar el número exacto de tarjetas KPI sin huecos vacíos. |

### Reglas de Ordenamiento Inteligente y *Action Titles* Dinámicos en DAX
1. **Ordenamiento:** Categorías siempre ordenadas por **valor descendente** (Top arriba/izquierda). Única excepción: ejes temporales (`Dim_Calendario`) o rangos ordinales (ej. `18–25`, `26–35`, `36–45`), ordenados siempre por su columna entera `Sort By Column`.
2. **Formato compacto:** Valores `>= 1,000,000` en `M` (`$4.2M`), `>= 1,000` en `K` (`$226.4K`), ratios en `0.0%` o `0.0x` para que ningún KPI se corte con `...`.
3. ***Action Title* Dinámico en DAX (plantilla lista para el gráfico principal):**
```dax
Title_Dinamico_TopCategoria =
VAR _TopTabla = TOPN( 1, ALLSELECTED( Dim_Categoria[Categoria] ), [Venta Neta], DESC )
VAR _TopNombre = MAXX( _TopTabla, Dim_Categoria[Categoria] )
VAR _TopValor = MAXX( _TopTabla, [Venta Neta] )
VAR _Participacion = DIVIDE( _TopValor, CALCULATE( [Venta Neta], ALLSELECTED( Dim_Categoria ) ) )
RETURN
IF(
    NOT ISBLANK( _TopNombre ),
    _TopNombre & " lidera con " & FORMAT( _TopValor, "$#,##0,.0K" ) & " (" & FORMAT( _Participacion, "0.0%" ) & " del total)",
    "Rendimiento por Categoría"
)
```

---

## 2. Los 12 Crímenes Visuales PROHIBIDOS (Bloqueados por la Skill)

1. **Paleta Arcoíris por Defecto:** Prohibido asignar 6 colores chillones distintos a un gráfico de barras cuando todos representan la misma métrica.
2. **Gráficos de Torta (`pieChart`) con >3 categorías** o con etiquetas encimadas.
3. **Tacómetros antiguos (`gauge`)** gigantes desperdiciando espacio: reemplazar por *New Card* o *Bullet Chart DAX SVG*.
4. **Doble Caja Visual:** Dejar fondo blanco opaco (`background.show = true`) y bordes encendidos en visuales montados sobre tarjetas ya dibujadas en el chasis `1920×1080`.
5. **Títulos por Defecto de Power BI:** Prohibido dejar `"Suma de Ingresos por Mes"`, `"Count of ID"`, `"Sum of Sales"`. Todo gráfico lleva un **Título Ejecutivo en Pregunta o *Action Title*** (*"¿Qué categorías impulsan el crecimiento?"* o *"Tecnología concentra el 37% de la venta"*).
6. **Redundancia Eje + Etiquetas:** Si el gráfico de barras muestra los valores exactos en cada barra, **elimina el eje numérico y las líneas de cuadrícula**.
7. **Etiquetas en Diagonal (45°):** Si los nombres de categoría son largos, usa **Barras Horizontales**, nunca columnas verticales con texto torcido.
8. **Bajo Contraste Silencioso:** Texto gris pálido `#9CA3AF` sobre fondo blanco `#FFFFFF` (ratio `2.5:1` — falla WCAG), o texto negro sobre tarjeta azul oscura.
9. **Tipografía Diminuta (`< 11 pt`):** Prohibido el default de Power BI de `8–10 pt` en ejes, leyendas o tablas.
10. **Saturación de Visuales:** Máximo **4 a 6 visuales analíticos** por página (adicionales a la fila de 4–6 KPIs). Si hay más preguntas, crea una pestaña adicional en la barra de navegación de la Data App.
11. **Tablas tipo Excel crudo:** Sin padding (`rowPadding < 6`), sin alineación numérica, sin barras inline ni pills de estado.
12. **Bookmarks rotos:** Un botón de abrir/cerrar panel de filtros **NUNCA** debe tener la propiedad `Data` activada (si no, borra las selecciones del usuario).

---

## 3. Cuándo activar el Modo Híbrido Opcional (`HTML Content` / `Deneb Vega-Lite`)

La skill usa **100% Power BI Nativo + DAX SVG por defecto**. Solo propone activar un visual certificado gratuito de AppSource cuando el usuario pide explícitamente:
- **`HTML Content` (certificado Microsoft):** tarjetas KPI con animaciones CSS, efecto 3D Dual Flip (ver también skill `powerbi-developer-pbip`) o layouts de tarjetas de notificación ultra complejos.
- **`Deneb` (Vega-Lite certificado Microsoft):** gráficos estadísticos que Power BI nativo no soporta limpiamente (ej. curvas de demanda con bandas de error/intervalo de confianza como la referencia de Volume Shaper, violin plots, slope charts complejos o heatmaps con barras marginales integradas en un solo objeto).
