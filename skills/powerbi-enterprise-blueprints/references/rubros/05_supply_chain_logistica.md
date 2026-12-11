# PROYECTO POWER BI ENTERPRISE (2026): SUPPLY CHAIN, LOGÍSTICA & INVENTARIOS

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una **Supply Chain Control Tower** orientada a Dirección de Operaciones, Logística, Compras y S&OP, respondiendo:
- ¿Cumplimos las entregas completas y a tiempo (**OTIF**, **On-Time**, **In-Full / Fill Rate**)?
- ¿Dónde se inmoviliza el capital (**DOH**, **SLOB**, **Rotación**) y dónde hay quiebres?
- ¿Cuál es el costo logístico real por ruta/transportista y la precisión del pronóstico (**WAPE**)?

**Roles:** Equipo Enterprise BI + **Consultor Senior en Supply Chain Management, Compras, WMS/TMS & S&OP**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA SUPPLY CHAIN — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona ERP/WMS/TMS verificando múltiples fechas por orden (`Pedido`, `Prometida`, `Despacho`, `Entrega Real`), tablas de conversión física (cajas/pallets/kg), fletes a nivel cabecera vs línea y snapshots de inventario; (3) Entrega matriz de viabilidad, totales de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA SUPPLY CHAIN)
- **Tablas de Hechos (`Fact_*`):** `Fact_Entregas_Cabecera` (1 envío con `Costo_Flete`, `Km`, `Es_OnTime`), `Fact_Entregas_Detalle` (1 SKU × orden con `Es_InFull`, `Es_OTIF`), `Fact_Inventario_Diario` (**Semi-Aditiva**), `Fact_Ordenes_Compra` (Proveedores), `Fact_Forecast_Demanda`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (`USERELATIONSHIP` para múltiples fechas), `Dim_Hora`, `Dim_Producto` (`ABC_XYZ`, `Factor_Pallet`), `Dim_Almacen_CD`, `Dim_Transportista`, `Dim_Proveedor`, `Dim_Ruta_Geografia`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE SUPPLY CHAIN (`_Medidas`)
- **01_Nivel_Servicio:** **`On-Time %`**, **`In-Full / Fill Rate %`** (capado al 100% por línea), **`OTIF %`** (`↑ bueno`), **`Perfect Order Rate %`**, **`Lead Time Promedio (Días)`** (`↓ bueno`).
- **02_Inventarios (Semi-Aditivo):** **`Inventario Valorizado ($)`** (`LASTNONBLANK`), **`DOH (Días de Cobertura)`**, **`Rotación`**, **`SLOB ($ y %)`** (`↓ bueno`), **`Stockout %`** (`↓ bueno`).
- **03_Costos_y_S&OP:** `Costo Total Flete`, **`Costo por Unidad / Kg / Km`** (`↓ bueno`), **`% Flete/Venta`** (`↓ bueno`), **`Supplier OTIF %`**, **`Forecast Accuracy % (1 - WAPE)`** (`↑ bueno`) y **`Forecast Bias %`**.
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_CalcularWAPE` y `fn_SemaforoSLA_SVG`)** + **Simulador What-If** de liberación de Capital de Trabajo reduciendo `DOH`.

## 5. ERRORES SILENCIOSOS PROPIOS DE SUPPLY CHAIN (ADICIONALES A LOS 20 ESCUDOS)
1. Doble conteo de `Costo_Flete` al unir cabecera de envío con detalle de ítems.
2. `Fill Rate % > 100%` por sobre-entregas (usar `MIN(Entregada, Pedida)` por línea).
3. Confusión de `USERELATIONSHIP` / `CROSSFILTER` entre Fecha Pedido vs Entrega Real.
4. Usar `MAPE` estándar con demanda real = 0 (usar siempre **`WAPE`**).
5. Sumar Inventarios Diarios entre meses (siempre **semi-aditivo**).

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Jefes de CD ven su `ID_Almacen`; Compradores sus proveedores; Transportistas sus despachos.
- **OLS:** Ocultar `Costo_Unitario` y `Margen` a terceros.

## 7. ARQUITECTURA UX/UI SUPPLY CHAIN (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *caja logística 3D estilizada con etiqueta, mapa de ruta con pin de entrega o camión/almacén minimalista* + íconos de paquete, camión y almacén en tarjetas KPI.
- **Página 1 — Control Tower Ejecutiva:** 5 tarjetas KPI (OTIF %, Lead Time, Inventario $, DOH, % Flete/Venta) + Evolución OTIF vs Meta + **Mapa Azure Maps** de rutas/CDs + Causas de No-OTIF.
- **Página 2 — Salud de Inventario & S&OP:** Matriz **ABC–XYZ** + Diagnóstico Stock Óptimo vs Quiebre vs SLOB + Forecast Accuracy (`WAPE`) con **Micro-SVG**.
- **Página 3 — Transporte, Costos & Proveedores:** Scatter de Transportistas (`Costo/Km` vs `On-Time %`) + Ranking Proveedores + Simulador What-If de DOH.
- **Páginas Ocultas:** **Report Page Tooltip** de CD/Transportista + **Drill-Through** a *Trazabilidad de Envíos Atrasados*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
