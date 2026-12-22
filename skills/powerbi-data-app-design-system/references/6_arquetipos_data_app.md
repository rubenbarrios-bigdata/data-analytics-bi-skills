# Catálogo Oficial de los 6 Arquetipos Data App (Power BI PBIP 2026)

Todos los arquetipos operan en lienzo **`1920×1080 px`**, cumplen contraste **WCAG 2.1 (≥ 4.5:1 texto normal / ≥ 3.0:1 KPIs)**, piso tipográfico **`>= 11 pt`** y se generan con chasis HD + `layout_grid.json` sincronizado vía `scripts/generate_data_app_chassis.py`.

---

## Arquetipo 01: `01_atlas_dark` — ATLAS Dark SaaS
- **Ideal para:** Operaciones, Inventarios, Supply Chain Operativo, IT/Service Desk, Ciberseguridad, Cloud FinOps, SaaS, Contact Center, Manufactura.
- **Estructura `1920×1080`:**
  - **Left App Rail (`x: 0..240`):** Fondo `#0A101F`, logo/marca arriba, botones de navegación con **pill azul activa (`#1D4ED8`)**, estado de conexión/última actualización abajo (`● Actualizado`).
  - **Top Header (`x: 264..1896, y: 20..92`):** Saludo o título ejecutivo + subtítulo + selector de fecha/período compacto a la derecha + badge de usuario/área.
  - **Fila 1 — 4 Tarjetas KPI (`y: 112..244`):** Fondo `#131C31`, borde `1px #1E2D4A`, ícono vectorial a la izquierda, número bold `34 pt`, delta `↑ +2%` y **barra de acento de color en la base** (azul, esmeralda, ámbar, violeta).
  - **Fila 2 — Zona Analítica Principal (`y: 264..660`):**
    - Izquierda (62%): Gráfico de Área degradada (`Evolución Temporal`) con selector de ventana (`Últimos 30 días` / Field Parameter) en esquina superior derecha.
    - Derecha (38%): Donut limpio con **KPI total en el centro** y leyenda vertical con porcentajes alineados.
  - **Fila 3 — Operación & Alertas (`y: 680..1056`):**
    - Izquierda (68%): Tabla operativa reciente con **DAX SVG** (`↑ Entrada` verde / `↓ Salida` azul o badges de estado).
    - Derecha (32%): Panel de **Alertas y Notificaciones** (tarjetas de riesgo/aviso generadas con DAX SVG o New Card condicional).
- **Tokens WCAG:** Canvas `#0B1120` | Card `#131C31` | Border `#1F2E4D` | Text `#F8FAFC` (15.4:1) | Muted `#94A3B8` (6.4:1) | Accent `#3B82F6` / `#22C55E` / `#F59E0B`.

---

## Arquetipo 02: `02_tabsales_light` — TABSALES Clean Light SaaS
- **Ideal para:** Ventas, Retail, E-commerce, CRM B2B, Marketing Digital, Paid Media, Web/Portfolio Analytics.
- **Estructura `1920×1080`:**
  - **Top App Bar (`y: 16..84`):** Logo minimalista a la izquierda, **barra central de navegación en pills** (`Overview | Detail | Insights` con cápsula activa `#ECFDF5` + borde `#0D9488`) y botones **Filter** + **Reset/Export** a la derecha.
  - **Sub-header (`y: 96..152`):** Título de página (`26 pt`) + 1 línea de contexto analítico (`13 pt`).
  - **Fila 1 — 4 Tarjetas KPI con Sparkline (`y: 168..312`):** Fondo suave `#F6F7F5` con borde `1px #E2E8F0`, ícono minimalista arriba izquierda, valor grande `34 pt`, **pill de variación verde/roja** (`+29.5% ▲`) y **mini sparkline** en la base.
  - **Fila 2 — Análisis Principal (`y: 332..680`):**
    - Izquierda (56%): Tendencia en Área suave Teal con etiquetas de mínimo y máximo destacadas.
    - Derecha (44%): Desglose por categoría (3 mini KPIs superiores + Donut limpio + callout de insight automático *"Tecnología lidera ventas"*).
  - **Fila 3 — Rankings & Detalle (`y: 700..1056`):**
    - Izquierda (56%): Tarjeta Top 5 / Master-Detail con **avatares circulares**, **barras de datos inline (DAX SVG)** y variaciones.
    - Derecha (44%): Ranking regional con **barras horizontales con track de fondo** y porcentaje directo (o tabla de entregas con pills `On Time` / `At Risk`).
  - **Títulos en Páginas de Insights:** Formulaciones en **pregunta de negocio** (*"¿Cumplimos la meta de ventas?"*, *"¿Dónde ganamos vs perdemos?"*).
- **Tokens WCAG:** Canvas `#F3F4F6` | Surface `#FFFFFF` | KPI Card `#F8FAF9` | Border `#E2E8F0` | Text `#0F172A` (17.7:1) | Muted `#475569` (7.5:1) | Primary `#0D9488`.

---

## Arquetipo 03: `03_planning_ibcs_navy` — PLANNING IBCS Navy Enterprise
- **Ideal para:** Finanzas, Contabilidad, FP&A, Presupuesto (AC vs BU vs FC), Banca, Seguros, PMO, ESG, Sector Público, Pharma.
- **Estructura `1920×1080`:**
  - **Top Enterprise Banner (`y: 0..140`):** Banda azul marino profundo (`#0E2356 ➔ #16377A`):
    - Franja superior (`y: 0..48`): Logo + pestañas horizontales de módulos + botones de acción (`Reset`, `Notas`).
    - Franja inferior (`y: 52..136`): Título de vista + subtítulo a la izquierda; **4 tiles KPI translúcidos oscuros** (`#1A3B82`, texto `#FFFFFF`, delta verde menta `#6EE7B7`) alineados a la derecha.
  - **Left Filter Panel (`x: 16..276, y: 156..1060`):** Tarjeta blanca con filtros estructurados en bloques con **Button Slicers tipo pill**: Período, Escenario (`Real | Presupuesto | Forecast`), Métrica (`Field Parameter`) y Categoría.
  - **Main Workspace (`x: 292..1904, y: 156..1060`):**
    - Izquierda/Centro (60%): Arriba **Matriz Heatmap** de 12 meses con escala de azul + columna de variación `% YoY`; abajo **Columnas Comparativas IBCS** (Actual azul marino vs Año Anterior gris claro + fila de Δ%).
    - Derecha (40%): **Small Multiples** (cuadrícula 2×3 o 3×3 de categorías mostrando tendencia/varianza con encabezado verde/rojo por categoría).
- **Tokens WCAG:** Canvas `#F1F5F9` | Top Banner `#0F2557` | Card `#FFFFFF` | Border `#CBD5E1` | Text `#0F172A` | Primary `#1D4ED8` / `#0F2557` | Prior Year Gray `#CBD5E1`.

---

## Arquetipo 04: `04_teal_sidebar` — TEAL Executive Sidebar
- **Ideal para:** Recursos Humanos & People Analytics, Clínicas/Hospitales, Educación/EdTech, Dirección General, Legal/Compliance.
- **Estructura `1920×1080`:**
  - **Left Dark Sidebar (`x: 0..272, y: 0..1080`):** Fondo `#0F172A`:
    - Arriba: Logo + título del dashboard.
    - Bloque `NAVIGATION`: Botón activo blanco redondeado (`#FFFFFF`, texto `#0F172A`) + botones inactivos `#1E293B`.
    - Bloque `FILTERS`: Slicers en botones segmentados (`Mostrar como: # | %`, `Año`, `Segmento/Rating`) + botón `Limpiar Filtros`.
    - Bloque `COLOR LEGEND`: Escala visual `Low ➔ High` en tonos Teal.
  - **Fila 1 — 5 o 6 Tarjetas KPI con Sparkline (`x: 292..1896, y: 20..186`):** Tarjetas blancas redondeadas con ícono minimalista, número grande (`30–34 pt`) y **sparkline Teal** con etiqueta final.
  - **Fila 2 — 3 Visuales Analíticos (`x: 292..1896, y: 206..620`):**
    - Izquierda (36%): Barras horizontales monocromáticas Teal con **etiqueta dentro de la barra** o directa sin eje X.
    - Centro (28%): Donut/Anillo monocromático Teal vs Gris con total en el centro.
    - Derecha (36%): Barras apiladas 100% de distribución/satisfacción (escala Gris ➔ Teal oscuro).
  - **Fila 3 — Heatmap + Histograma (`x: 292..1896, y: 640..1060`):**
    - Izquierda (62%): Matriz **Heatmap** en escala Teal con **barras marginales de total** (DAX SVG o formato condicional).
    - Derecha (38%): Columnas verticales con degradado por magnitud (ej. rango etario / antigüedad).
- **Tokens WCAG:** Sidebar `#0F172A` | Canvas `#F4F6F8` | Card `#FFFFFF` | Text `#0F172A` | Primary Teal `#0D9488` / `#0F766E` | Neutral Gray `#94A3B8`.

---

## Arquetipo 05: `05_hero_split` — HERO Split Temático
- **Ideal para:** Transporte, Flotas, Concesiones Viales, Logística, Agroindustria, Turismo/Hotelería, Inmobiliaria, Salud Emergencias, Cine.
- **Estructura `1920×1080`:**
  - **Left Teal/Navy Filter Rail (`x: 0..250, y: 0..1080`):** Fondo `#0E5A7A` con botones de navegación arriba y matriz limpia de filtros en pills (`Conductor / Ruta / Mes`).
  - **Top Dark Hero Banner (`x: 250..1510, y: 0..230`):** Fondo `#0B1B34` con título grande blanco (`28 pt`), subtítulo y **motivo vectorial sutil temático** integrado en el fondo (mapa de rutas, silueta logística, skyline, etc.).
  - **3 Tarjetas KPI Flotantes (`x: 274..1486, y: 170..310`):** Tarjetas blancas con sombra suave **montadas sobre el corte entre el banner oscuro y el lienzo claro** (efecto *floating overlap* tipo app moderna; incluyen donut gauge limpio o número principal + secundario).
  - **Zona Analítica Central (`x: 274..1486, y: 332..1056`):**
    - Fila media: Barras verticales limpias + tabla/sparklines de costos fijos vs variables.
    - Fila inferior: 3 mini tarjetas de métricas destacadas + gráfico de línea/tendencia mensual con marcadores.
  - **Right Detail Panel (`x: 1510..1920, y: 0..1080`):** Columna blanca de **Ficha de Entidad Seleccionada** (ej. Unidad/Vehículo/Sucursal/Proyecto con ícono o ilustración arriba + donut de composición + desglose en barras horizontales).
- **Tokens WCAG:** Rail `#0E5A7A` | Hero `#0B1B34` | Canvas `#EEF2F6` | Card `#FFFFFF` | Text `#0F172A` | Primary `#0284C7`.

---

## Arquetipo 06: `06_obsidian_telemetry` — OBSIDIAN High-Contrast Telemetry
- **Ideal para:** Ventas Globales / Mapas Geográficos, Ciberseguridad SOC, Energía / Oil & Gas, Minería, Telecomunicaciones NOC, Deportes.
- **Estructura `1920×1080`:**
  - **Canvas Puro Oscuro (`#07090F`)** con tarjetas de fondo `#0E131F` y borde fino de alta precisión `1px #263043` (estética sala de control / telemetría).
  - **Header (`y: 16..84`):** Título en mayúsculas/bold (`26 pt`) a la izquierda, **pills de años/períodos** con el activo resaltado en color focal (`#F43F5E` o `#06B6D4` según rubro), banda de KPIs rápidos al centro y botones de navegación con íconos a la derecha.
  - **Columna Izquierda (`x: 20..420, y: 104..660`):** Selector/buscador de región arriba + Donut de segmentos con etiquetas directas.
  - **Centro Protagonista (`x: 440..1360, y: 104..660`):** **Mapa coroplético / geográfico** (o visual protagonista del rubro) rodeado de **4 callouts KPI limpios en las esquinas** (Clientes, Ventas Globales, Margen Bruto %, Margen Neto %).
  - **Fila Inferior (`x: 20..1360, y: 680..1060`):** Tendencia multilínea por categoría (izquierda) + Top 5 Productos/Activos en barras limpias (derecha).
  - **Columna Derecha Leaderboard (`x: 1380..1900, y: 104..1060`):** Tabla ranking completa con **bandera/ícono + nombre + barra horizontal de datos DAX SVG + valor y %**.
- **Tokens WCAG:** Canvas `#07090F` | Card `#0E131F` | Border `#2A3447` | Text `#F8FAFC` (17.8:1) | Focal `#F43F5E` (o `#38BDF8` si no es alerta roja) | Muted `#94A3B8`.
