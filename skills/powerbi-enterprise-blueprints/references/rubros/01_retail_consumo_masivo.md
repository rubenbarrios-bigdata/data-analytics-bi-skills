# PROYECTO POWER BI ENTERPRISE (2026): RETAIL & CONSUMO MASIVO OMNICANAL

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una solución de Business Intelligence para **Retail y Consumo Masivo** orientada a Dirección Comercial, Category Managers, Gerentes de Tienda y Planning de Inventario, respondiendo:
- ¿Cuánto vendemos realmente (Venta Bruta vs Neta tras devoluciones y descuentos) y qué margen real deja cada categoría y SKU?
- ¿Cuál es el desempeño real de tiendas comparables (**Same-Store Sales / LFL**) frente a aperturas o cierres recientes?
- ¿Dónde perdemos venta por **quiebres de stock (OOS)** o erosionamos utilidad por **descuentos excesivos / merma**?

**Roles:** Equipo Enterprise BI + **Consultor Senior de Retail Merchandising, Category Management & Omnicanalidad**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA RETAIL — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona fuentes POS/ERP/WMS/Presupuesto verificando granularidad (ticket vs línea de ítem), tratamiento de devoluciones, fechas de apertura/cierre de tiendas y costos unitarios históricos; (3) Entrega matriz de viabilidad, totales de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA RETAIL)
- **Tablas de Hechos (`Fact_*`):**
  - `Fact_Ventas_Detalle`: Granularidad = 1 línea de producto por ticket (`ID_Ticket`, `Linea_ID`, `FechaKey`, `ID_Tienda`, `ID_Producto`, `ID_Cliente`, `ID_Canal`, `ID_Promocion`, `Cantidad`, `Venta_Bruta`, `Descuento`, `Devolucion`, `Venta_Neta`, `Costo_Mercaderia_COGS`).
  - `Fact_Inventario_Snapshot`: Granularidad = Foto diaria/semanal × Tienda × SKU (**Semi-Aditiva**: `Stock_Unidades`, `Stock_Valorizado`, `Stock_Minimo`, `Es_Quiebre_Stock`).
  - `Fact_Presupuesto_Retail`: Granularidad = Mes × Tienda × Categoría (`Venta_Presupuesto`, `Margen_Presupuesto`).
- **Dimensiones Conformadas (`Dim_*`):**
  - `Dim_Calendario`: Con soporte **Calendar-Based Time Intelligence (DAX 2026)** para **Calendario Retail 4-4-5 / 4-5-4** (`TOTALWTD`, `PREVIOUSWEEK`).
  - `Dim_Tienda` (`Formato_Tienda`, `Metros_Cuadrados_M2`, `Region`, `Fecha_Apertura`, `Fecha_Cierre`, `Es_Comparable_LFL`), `Dim_Producto` (`Departamento ➔ Categoría ➔ Subcategoría ➔ Marca ➔ SKU`, `Clasificacion_ABC`), `Dim_Canal`, `Dim_Promocion`, `Dim_Cliente`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE RETAIL (`_Medidas`)
- **01_Ventas_y_Rentabilidad:** `Venta Bruta`, `Descuentos`, `Devoluciones`, **`Venta Neta`**, `COGS`, **`Margen Bruto $`**, **`Margen Bruto %`** (`↑ bueno`), **`Same-Store Sales (LFL) YoY %`**, **`Venta por m²`**, **`Tasa de Descuento %`** (`↓ bueno`).
- **02_Eficiencia_Comercial_y_Ticket:** `Total Tickets` (`DISTINCTCOUNT(ID_Ticket)`), **`Ticket Promedio (ATV)`**, **`Unidades por Ticket (UPT)`**, **`Precio Promedio Realizado (AUR)`**, **`Tasa de Devolución %`** (`↓ bueno`).
- **03_Inventario_y_Abastecimiento (Semi-Aditivo):** **`Stock Final (Unidades / $)`** (`LASTNONBLANK`), **`Tasa de Quiebre de Stock (OOS %)`** (`↓ bueno`), **`Días de Inventario (DOH)`**, **`Rotación de Inventario`**, **`GMROI`**.
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_DeltaYoY_Seguro` y `fn_BadgeEstado_SVG`)** + **Field Parameter** (`Venta Neta`, `Margen Bruto $`, `Unidades`, `Tickets`) + **Simulador What-If** de impacto en Margen variando `% Descuento` (±5%).

## 5. ERRORES SILENCIOSOS PROPIOS DE RETAIL (ADICIONALES A LOS 20 ESCUDOS)
1. Confundir `COUNTROWS` (líneas) con `Total Tickets` (`DISTINCTCOUNT(ID_Ticket)`).
2. Sumar Inventario a lo largo del tiempo (`Fact_Inventario_Snapshot` es estrictamente **semi-aditiva**).
3. Mezclar tiendas nuevas en el crecimiento YoY sin aislar **Same-Store Sales (LFL)**.
4. Doble conteo de `Metros_Cuadrados_M2` o Presupuesto mensual en granularidad diaria (controlar con `ISINSCOPE()`).
5. Reconciliación contable obligatoria: `Venta Bruta - Descuentos - Devoluciones = Venta Neta`.

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico (`USERPRINCIPALNAME()`):** Gerentes Regionales ven su `Region`; Jefes de Tienda ven su `ID_Tienda`; Category Managers ven su `Departamento/Categoría`.
- **OLS:** Restringir `COGS` y `Margen Bruto %` a perfiles no autorizados.

## 7. ARQUITECTURA UX/UI RETAIL (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *cliente con carrito de compras omnicanal, escaparate/tienda moderna isométrica o etiqueta de precio + bolsa de compras minimalista* + íconos de ticket, tienda y stock en tarjetas KPI.
- **Página 1 — Resumen Ejecutivo Omnicanal:** 5 tarjetas KPI (*New Card* con *Trend Charts*: Venta Neta, Margen Bruto %, LFL YoY %, Ticket Promedio, OOS %) + Combo IBCS Venta Neta vs Presupuesto y Margen % + Barras horizontales por Categoría con *Action Title* dinámico + Cascada de Venta Bruta a Utilidad Bruta.
- **Página 2 — Category Management & Rentabilidad:** Scatter Plot (`Venta Neta` vs `Margen Bruto %` con líneas promedio) + Matriz Categoría/SKU con **Micro-SVG** (sparkline 12M, barra cumplimiento y pill ABC) + Simulador What-If de descuentos.
- **Página 3 — Operación de Tiendas & Inventario:** Mapa/Ranking de Tiendas por Venta/m² y LFL % + Alerta Top SKUs en Quiebre de Stock (OOS) con venta perdida estimada.
- **Páginas Ocultas:** **Report Page Tooltip** de SKU + **Drill-Through** a *Ficha de Tienda* y *Ficha de SKU*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
