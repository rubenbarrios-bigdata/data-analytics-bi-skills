---
name: powerbi-data-app-design-system
description: "Sistema de Diseño tipo Data App para Power BI PBIP (Estándar 2026) con resultado visual de última generación a la primera ejecución. La IA actúa como Director de Arte BI proactivo eligiendo automáticamente el mejor de 6 Arquetipos Data App (ATLAS Dark SaaS, TABSALES Clean Light, PLANNING IBCS Navy, TEAL Executive Sidebar, HERO Split Temático, OBSIDIAN Telemetry), la paleta WCAG 60-30-10 y los gráficos óptimos (100% Power BI Nativo + DAX SVG por defecto, con HTML Content/Deneb opcional). Incluye motor generador de chasis 1920x1080 SVG->PNG sincronizado con layout_grid.json, 6 Theme.json WCAG (>=11pt), Golden Templates PBIR, biblioteca DAX Micro-SVG y auditor matemático de contraste WCAG + colisiones geométricas + TMDL UTF-8 sin BOM."
---

# Power BI Data App Design System (Estándar 2026 · "Óptimo a la Primera")

## Propósito Operativo
Esta skill elimina el principal cuello de botella de los dashboards generados con IA: **el retrabajo visual** (diseños básicos, paletas arcoíris, mal contraste, gráficos genéricos o visuales encimados). Convierte cualquier reporte `.pbip` (PBIR GA + TMDL) en una **Data App moderna de última generación** (estética SaaS / Executive Product UI) **desde la primera entrega**, trabajando en sinergia directa con `powerbi-enterprise-blueprints` (que aporta el Esquema Estrella, los 28 rubros, DAX 2026 y los 20 Escudos Silenciosos).

---

## 1. Protocolo Director de Arte Proactivo ("La IA Elige Primero")

> [!IMPORTANT]
> **REGLA DE ORO UX/UI:** Nunca interrogues al usuario desde cero sobre colores, tipos de gráficos o distribución de pantalla. Tú eres el **Director de Arte & Arquitecto Visual Senior**:
> 1. Analiza el **rubro, la audiencia y los datos reales** en la Etapa 0.
> 2. **Elige automáticamente y justifica en 3 líneas:**
>    - El **Arquetipo Data App óptimo** (de los 6 del catálogo).
>    - La **paleta WCAG 60–30–10** (monocromática + 1 acento focal; prohibida la paleta arcoíris).
>    - Los **gráficos exactos y componentes DAX Micro-SVG** para cada KPI y dimensión.
> 3. **Ejecuta `scripts/generate_data_app_chassis.py`** para generar una **vista previa real `1920×1080` PNG** del chasis propuesto (con el nombre del proyecto, pestañas y bloques) y muéstrasela al usuario.
> 4. Pide una aprobación simple: *"Esta es mi propuesta recomendada de Data App (Arquetipo X + gráficos Y). ¿Aprobado para construir el `.pbip`, o quieres ajustar algún detalle?"*

### Matriz Automática de Selección (Rubro / Caso de Uso ➔ Arquetipo Data App)
Consulta la especificación completa de cada arquetipo en [6_arquetipos_data_app.md](./references/6_arquetipos_data_app.md):

| Rubro / Escenario Detectado | Arquetipo Elegido Automáticamente | Theme JSON (`examples/themes/`) | ADN Visual |
| :--- | :--- | :--- | :--- |
| **Operaciones, Inventario, IT/SecOps, Cloud FinOps, SaaS, Contact Center, Manufactura** | **`01_atlas_dark`** *(ATLAS Dark SaaS)* | `01_Theme_ATLAS_Dark_SaaS.json` | Rail izquierdo oscuro con pill azul activo, KPIs oscuros con ícono + delta + barra inferior de color, área degradada, donut con total central, tabla con flechas y panel de alertas. |
| **Ventas, Retail, E-commerce, CRM B2B, Marketing Digital, Portfolio/Web Analytics** | **`02_tabsales_light`** *(TABSALES Clean Light)* | `02_Theme_TABSALES_Clean_Light.json` | Top pill navbar (`Overview \| Detail \| Insights`), lienzo perla con tarjetas blancas 1px, KPIs con sparkline + badge verde, títulos en pregunta, tablas con avatares, barras inline y pills `Active / On Time / At Risk`. |
| **Finanzas, Contabilidad, FP&A, Banca/Seguros, PMO, ESG, Sector Público, Pharma** | **`03_planning_ibcs_navy`** *(PLANNING IBCS Navy)* | `03_Theme_PLANNING_IBCS_Navy.json` | Banner superior azul marino profundo con pestañas + 4 KPIs integrados, sidebar izquierdo de filtros segmentados, Heatmaps, Small Multiples y comparativas IBCS AC vs PY. |
| **RRHH / People Analytics, Salud, Educación, Dirección General, Legal/GRC** | **`04_teal_sidebar`** *(TEAL Executive Sidebar)* | `04_Theme_TEAL_Executive_Sidebar.json` | Sidebar izquierdo oscuro (navegación + filtros en pills + leyenda de color) + lienzo blanco limpio, 6 KPIs con sparkline, paleta monocromática Teal/Gris y matriz Heatmap con barras marginales. |
| **Logística, Supply Chain, Flotas, Transporte, Agro, Turismo, Real Estate, Cine** | **`05_hero_split`** *(HERO Split Temático)* | `05_Theme_HERO_Split_Thematic.json` | Rail izquierdo de filtros en pills, hero banner superior oscuro con motivo vectorial sutil del rubro, KPIs blancos flotantes sobre el corte y panel derecho de ficha/detalle. |
| **Ventas Globales, Geopolítica/GIS, Energía/Oil&Gas, Minería, Telco NOC, Deportes** | **`06_obsidian_telemetry`** *(OBSIDIAN Telemetry)* | `06_Theme_OBSIDIAN_Telemetry.json` | Fondo negro carbón de altísimo contraste, 1 solo color focal vibrante en escala monocromática, mapa/visual central protagonista, ranking lateral con barras inline y pills de período arriba. |

---

## 2. Arquitectura de 3 Capas Sincronizadas (Compatibilidad 100% Nativa por Defecto)

Por defecto, toda Data App se construye en **Modo Puro Nativo + DAX SVG** *(funciona en cualquier empresa y PC sin instalar visuales de terceros de AppSource ni sufrir bloqueos de TI)*. Los visuales certificados opcionales (`HTML Content` / `Deneb Vega-Lite`) solo se activan si el usuario solicita explícitamente un visual no nativo (ej. globo 3D, barras de error estadísticas o diagramas personalizados).

### Capa 1 — Chasis HD `1920×1080` + Mapa de Coordenadas Exactas (`generate_data_app_chassis.py`)
- **Nunca dibujes tarjetas sueltas a mano ni calcules coordenadas `x, y, w, h` de memoria.**
- **Adapta `--kpi-count` (`3`, `4`, `5` o `6`)** a la cantidad real de KPIs estratégicos del dataset (no inventes tarjetas vacías ni amontones 2 KPIs en 1 caja).
- Ejecuta siempre:
  ```powershell
  python "C:\Users\ismar\.gemini\config\skills\powerbi-data-app-design-system\scripts\generate_data_app_chassis.py" `
    --archetype 02_tabsales_light `
    --kpi-count 4 `
    --title "Dashboard Ejecutivo" `
    --subtitle "Resumen de rendimiento operativo y comercial" `
    --pages "Inicio,Detalle,Insights" `
    --active-page 0 `
    --output-dir ".\assets\chassis"
  ```
- El script genera **simultáneamente**:
  1. `chassis_<arquetipo>_p<N>.svg` y `chassis_<arquetipo>_p<N>.png` (`1920×1080` listo para asignar como **Wallpaper / Page Background** en PBIR al 100% Fit).
  2. `layout_grid_<arquetipo>_p<N>.json`: el contrato exacto de coordenadas `{x, y, width, height}` (ya con padding interno descontado) para cada KPI, gráfico, tabla, slicer y botón de navegación.
- **Regla de transparencia sobre chasis:** Todos los visuales PBIR colocados dentro de una tarjeta del chasis **DEBEN tener `background.show = false` (o `transparency: 100`) y `border.show = false`** para que el contenedor Bento del chasis brille limpiamente sin "doble caja".

### Capa 2 — Visuales Nativos 2026 *Golden Templates* (`examples/pbir_visuals/`)
Antes de escribir cualquier `visual.json` en `.Report/definition/pages/.../visuals/`, consulta las **10 plantillas reales pre-estilizadas** en `examples/pbir_visuals/`:
- `01_new_card_kpi_with_reference.json` — *New Card Visual* con ícono, callout `32–38 pt`, etiqueta de referencia Δ% YoY y sparkline.
- `02_bar_chart_ranking_clean.json` — Barras horizontales ordenadas con etiqueta directa, eje X oculto, cero cuadrículas y resaltado focal.
- `03_area_trend_clean.json` — Línea/Área con degradado suave, último valor destacado, cuadrículas sutiles y eje limpio.
- `04_donut_kpi_center.json` — Anillo minimalista (máx. 2–4 categorías) con KPI total en el centro y leyenda alineada.
- `05_matrix_heatmap_microsvg.json` — Tabla ejecutiva con `rowPadding >= 6`, encabezados bold `13 pt` y columnas `ImageUrl` para DAX SVG.
- `06_button_slicer_pills.json` — *Button Slicer* en pills redondeadas con estados Selected/Hover/Default claros.
- `advanced/07_column_ibcs_variance.json` — Columnas comparativas IBCS (Actual en color primario vs Año Anterior/Meta en gris neutro).
- `advanced/08_matrix_heatmap_conditional.json` — Matriz Heatmap 2D con escala monocromática y totales limpios.
- `advanced/09_small_multiples_grid.json` — Cuadrícula *Small Multiples* 2×3 / 3×3 para comparar múltiples categorías sin espagueti.
- `advanced/10_stacked_bar_100_clean.json` — Barras apiladas 100% monocromáticas con etiquetas directas (ideal para satisfacción, estados o mix).

### Capa 3 — Biblioteca DAX Micro-SVG (`references/dax_svg_components.md`)
En toda tabla, matriz o tarjeta que requiera acabado de aplicación web, usa las medidas DAX SVG nativas (`DataCategory = "ImageUrl"`) documentadas en [dax_svg_components.md](./references/dax_svg_components.md):
- **Status Pills:** `Active / Inactive`, `On Time / At Risk`, `Crítico / Normal` (con contraste WCAG verificado).
- **Avatares circulares con iniciales** (`RB`, `TA`, `HL`) y **badges de movimiento** (`↑ Entrada` / `↓ Salida`).
- **Barras de progreso / datos inline** con etiqueta numérica limpia.
- **Sparklines vectoriales** de 12 períodos y **Bullet Charts** (Real vs Meta).
- **Barra de acento inferior KPI (estilo ATLAS)** y **Tarjetas de Alerta / Notificación**.

---

## 3. Reglas Inquebrantables de Color, Contraste y Gráficos

Consulta la guía completa en [chart_selection_and_antipatterns.md](./references/chart_selection_and_antipatterns.md):

1. **Prohibida la paleta arcoíris:** Usa **1 color primario focal** (para la métrica/serie protagonista o categoría líder), **tonos neutros/grises** para el resto de contexto, y colores semánticos (**Verde / Rojo / Ámbar**) **exclusivamente** para varianzas positivas/negativas y alertas.
2. **Contraste WCAG 2.1 Obligatorio (auditado matemáticamente):**
   - Texto normal (`11–17 pt`): ratio **≥ 4.5:1** respecto al fondo real de su tarjeta/chasis.
   - Títulos grandes y Callouts KPI (`≥ 18 pt` o `≥ 14 pt bold`): ratio **≥ 3.0:1**.
   - **Prohibido:** texto gris claro sobre fondo blanco, texto oscuro sobre tarjetas dark, o texto blanco sobre tonos pastel/celeste claro.
3. **Escala Tipográfica Piso ≥ 11 pt:** Ningún eje, leyenda, etiqueta, slicer o nota puede bajar de `11 pt` (Header `24–28 pt`, Callout KPI `32–40 pt`, Títulos de gráfico `15–17 pt`, Etiquetas/Leyendas/Slicers `12–13 pt`, Ejes `11–12 pt`).
4. **Cero Ruido Visual, Adaptación por Cardinalidad y *Action Titles* Dinámicos:**
   - **Adaptación estricta al perfil real del dato** (ver árbol completo en [chart_selection_and_antipatterns.md](./references/chart_selection_and_antipatterns.md)):
     - *Cardinalidad:* `2–4` valores ➔ **Donut** | `5–10` valores ➔ **Barras horizontales** | `>10` valores ➔ **Top N + "Otros"** o **Tabla con Barra Inline DAX SVG**.
     - *Profundidad temporal:* `≥ 6` períodos ➔ **Área / Sparkline** | `2–5` períodos ➔ **Columnas verticales** | `1` período ➔ **reemplaza tendencia por comparativa por segmento o Real vs Meta**.
     - *Sin columna geográfica:* sustituye automáticamente cualquier slot de Mapa por **Scatter Plot** o **Matriz Heatmap**.
   - **Ordenamiento inteligente obligatorio:** ordena siempre categorías por **métrica descendente** (nunca alfabético, salvo ejes temporales o rangos ordinales ordenados por columna numérica).
   - **Títulos inteligentes (*Action Titles* dinámicos en DAX):** usa preguntas de negocio o medidas DAX que revelen el hallazgo real (ej. `"Tecnología lidera con $226K (+18.4% YoY)"`). **PROHIBIDO** dejar títulos automáticos como *"Suma de Ventas por Mes"*.
   - Si activas **Data Labels** en barras horizontales, **oculta el eje numérico redundante** y las líneas de cuadrícula.
   - **Prohibidos:** gráficos de torta con >3 categorías, gráficos 3D, tacómetros antiguos, barras verticales con etiquetas inclinadas a 45° y tablas crudas tipo hoja de cálculo sin formato condicional o Micro-SVG.
5. **Interactividad Obligatoria de Data App:**
   - Navegación entre páginas con **botón activo resaltado** (pill).
   - Botón visible **"Limpiar Filtros"** (Bookmark con `Data` activado) o barra de filtros colapsable limpia.
   - *Field Parameter* como pills clicables cuando existan 2–4 métricas alternables (`Ventas | Margen | Unidades`).
   - Al menos 1 **Report Page Tooltip** estilizado (`380×240 px`) y **Drill-Through** con botón `"← Volver"` cuando exista vista de detalle.

---

## 4. Puerta de Calidad Pre-Entrega (Auditor Automático Obligatorio)

> [!CAUTION]
> **NO ENTREGUES NINGÚN `.pbip` SIN PASAR ESTA PUERTA EN VERDE (`exit code 0`).**

Antes de indicarle al usuario *"ya puedes abrir Power BI Desktop"*, ejecuta obligatoriamente el auditor integral:

```powershell
python "C:\Users\ismar\.gemini\config\skills\powerbi-data-app-design-system\scripts\audit_data_app_pbir.py" `
  "<RUTA_CARPETA_PBIP>" `
  --grid "<RUTA_layout_grid.json>" `
  --preview-out ".\audit_wireframe.png"
```

El script valida automáticamente en una sola pasada:
1. **Contraste WCAG 2.1 real** en el `Theme.json` y en las combinaciones texto/fondo de los visuales PBIR (`>= 4.5:1` / `>= 3.0:1`).
2. **Geometría PBIR:** detecta **colisiones/solapamientos** entre visuales, **desbordes** fuera del canvas `1920×1080` y visuales que invaden bordes de tarjetas.
3. **Higiene Visual:** detecta visuales con fondo blanco opaco tapando el chasis oscuro, títulos por defecto sin personalizar (`Sum of`, `Suma de`, `Count of`) y cualquier propiedad `fontSize < 11`.
4. **Integridad TMDL:** verifica `0` archivos `.tmdl` con UTF-8 BOM (`0xEF 0xBB 0xBF`).
5. **Radiografía Visual (`audit_wireframe.png`):** dibuja el mapa real de todas las cajas de tus `visual.json` sobre el chasis `1920×1080`. **Inspecciona esa imagen con `read_file` antes de entregar**; si detectas cualquier defecto visual o error del auditor, corrígelo tú mismo primero y vuelve a auditar hasta obtener `0 errores`.
