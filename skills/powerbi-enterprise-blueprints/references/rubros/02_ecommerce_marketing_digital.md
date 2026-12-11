# PROYECTO POWER BI ENTERPRISE (2026): E-COMMERCE & MARKETING DIGITAL (GROWTH & ATTRIBUTION)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma de inteligencia comercial y performance marketing para **E-commerce** orientada a Head of Growth, CMO, E-commerce Manager y Performance Analysts, respondiendo:
- ¿Cuánto cuesta adquirir un cliente (**CAC**) frente al valor real que genera (**LTV** y **LTV/CAC**)?
- ¿Qué campañas y canales generan verdadero retorno rentable (**ROAS**, **MER / Blended ROAS**, **Margen de Contribución tras Ads y Envío**)?
- ¿En qué paso del embudo (`view_item ➔ add_to_cart ➔ begin_checkout ➔ purchase`) perdemos conversión y cuál es la **retención por cohortes**?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Digital Analytics (GA4/BigQuery), Paid Media Attribution & E-commerce Growth**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA E-COMMERCE — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs (BigQuery/GA4/Shopify/Meta/Google Ads), permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona granularidades (eventos GA4 vs órdenes transaccionales vs gasto diario Ads), moneda base, zonas horarias (UTC vs local) y criterios de atribución; (3) Entrega matriz de viabilidad, totales de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA E-COMMERCE)
- **Tablas de Hechos (`Fact_*`):**
  - `Fact_Ordenes_Ecommerce`: Granularidad = 1 orden (`ID_Orden`, `FechaKey`, `ID_Cliente`, `ID_Canal_UTM`, `ID_Campana`, `ID_Dispositivo`, `Subtotal`, `Descuento_Cupon`, `Costo_Envio_Cobrado`, `Costo_Envio_Real`, `Comision_Pasarela`, `Venta_Neta`, `COGS`, `Estado_Orden`).
  - `Fact_Items_Ecommerce`: Granularidad = 1 SKU por orden (evita duplicar envío y comisiones).
  - `Fact_Inversion_PaidMedia`: Granularidad = Día × Plataforma × Campaña (`Impresiones`, `Clics`, `Inversion_Ads`, `Conversiones_Plataforma`).
  - `Fact_Funnel_GA4`: Granularidad = Día × Canal × Dispositivo (`Sesiones`, `Usuarios_Activos`, `View_Item`, `Add_To_Cart`, `Begin_Checkout`, `Purchases`).
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (`Mes_Cohorte`), `Dim_Cliente` (`Fecha_Primera_Compra`, `Mes_Cohorte_Adquisicion`, `Segmento_RFM`), `Dim_Canal_UTM`, `Dim_Campana`, `Dim_Producto`, `Dim_Dispositivo`, `Dim_Geografia`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE E-COMMERCE (`_Medidas`)
- **01_Ingresos_y_Unit_Economics:** `Ingresos Netos`, **`AOV`**, **`Margen de Contribución (CM2/CM3)`** (`Ingresos Netos - COGS - Envío Real - Pasarela - Ads`), **`Tasa Cancelación/Reembolso %`** (`↓ bueno`).
- **02_Paid_Media_y_Eficiencia:** `Inversión Total Ads`, `CTR %`, `CPC`, `CPM`, **`ROAS de Canal`**, **`MER (Blended ROAS)`** (`↑ bueno`), **`CPA`**, **`CAC (sobre Clientes Nuevos)`** (`↓ bueno`).
- **03_Funnel_y_Conversion:** **`CVR %`**, **`Tasa Add-to-Cart %`**, **`Abandono de Carrito %`** (`↓ bueno`), **`Abandono de Checkout %`** (`↓ bueno`).
- **04_Retencion_y_Cohortes:** `Clientes Nuevos` vs `Recurrentes`, **`Tasa Recompra %`**, **`LTV`**, **`Ratio LTV/CAC`** (`>= 3.0x`) y **Matriz de Cohortes** (`Mes 0` a `Mes +12`).
- **05_DAX_Avanzado_2026:** **DAX UDF (`fn_RatioSeguro_KPI` y `fn_TasaAbandono`)** + **Field Parameter** + **Simulador What-If** variando `CVR %` y `CPC`.

## 5. ERRORES SILENCIOSOS PROPIOS DE E-COMMERCE (ADICIONALES A LOS 20 ESCUDOS)
1. Sumar conversiones reportadas por Meta + Google + TikTok (*Double Attribution*); usar el backend de órdenes como fuente única de ingresos y calcular **MER**.
2. Duplicar `Costo_Envio` y `Comision_Pasarela` al cruzar con `Fact_Items_Ecommerce`.
3. Mezclar zonas horarias (GA4 en UTC vs pasarela en hora local).
4. Calcular `CAC` dividiendo entre Órdenes Totales en vez de **Clientes Nuevos**.
5. Promediar `CTR %`, `CVR %` o `ROAS` diarios en lugar de ratios agregados.

## 6. SEGURIDAD (RLS / OLS)
- **RLS:** Agencias/países ven solo sus campañas/países.
- **OLS / PII:** Ocultar `COGS` y `Margen Contribución` a agencias externas; usar `Cliente_Hash_ID`.

## 7. ARQUITECTURA UX/UI E-COMMERCE (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *smartphone con carrito de compras online, paquete e-commerce con trazos digitales o laptop checkout minimalista* + íconos de carrito, clic y cohete Growth en tarjetas KPI.
- **Página 1 — Executive Growth Overview:** 5 tarjetas KPI (Ingresos Netos, MER/ROAS, Margen Contribución, CAC vs LTV, CVR %) + Evolución diaria Ingresos vs Inversión Ads + Desempeño por Canal.
- **Página 2 — Paid Media & Eficiencia de Campañas:** Scatter Plot (Inversión vs ROAS, burbuja = Margen Contribución) + Matriz con **Micro-SVG** (consumo presupuesto y pill `● Escalar / ● Optimizar / ● Pausar`).
- **Página 3 — Funnel de Conversión & Dispositivos:** Embudo paso a paso comparando Mobile vs Desktop + Top Productos alto tráfico / baja conversión.
- **Página 4 — Cohortes, Retención & LTV:** Mapa de calor de cohortes mensuales + Mix Clientes Nuevos vs Recurrentes.
- **Páginas Ocultas:** **Report Page Tooltip** de Campaña + **Drill-Through** a *Detalle Campaña / SKU*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
