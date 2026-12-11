# PROYECTO POWER BI ENTERPRISE (2026): INDUSTRIA FARMACÉUTICA, BIOTECNOLOGÍA & LIFE SCIENCES (PHARMA)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma de **Commercial Excellence Pharma, Market Access & Supply Farmacéutico**, respondiendo:
- **Mercado (IQVIA / Close-Up):** ¿Cuál es nuestro **Market Share %** (Unidades/Valores), **Evolution Index (EI)** frente a la clase ATC y **Share of Prescriptions (TRx / NRx)** en ventana **MAT 12M**?
- **SFE (Visita Médica):** ¿Cumplimos **Cobertura (`Reach %`)**, **Frecuencia** y **Target Attainment %**?
- **Supply Farmacéutico:** ¿Cómo se compara **Sell-In vs Sell-Out** y qué lotes están en riesgo de vencimiento (**FEFO < 6M**)?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Pharma Commercial Analytics (IQVIA/Close-Up/Veeva SFE), Market Access & Calidad GxP/FEFO**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA PHARMA — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona ERP Sell-In, auditorías IQVIA/Close-Up, Veeva CRM y Stock por Lote verificando definición de **Clase Terapéutica ATC** (mercado relevante), ventana **MAT 12M**, realineación de Bricks (**SCD Tipo 2**) y fechas de caducidad FEFO; (3) Entrega matriz de viabilidad, totales de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA PHARMA)
- **Tablas de Hechos (`Fact_*`):** `Fact_Mercado_SellOut_Prescripciones`, `Fact_Ventas_SellIn_ERP`, `Fact_Visita_Medica_SFE`, `Fact_Inventario_Lotes_FEFO` (**Semi-Aditiva**).
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (`Ciclo_Visita_Medica`, ventana `MAT`), `Dim_Producto_Molecula` (`Franquicia ➔ ATC ➔ Molécula ➔ Marca ➔ SKU`, `Es_Propio`), `Dim_Territorio_Brick` (**SCD Tipo 2**), `Dim_Medico_Target`, `Dim_Canal_Farmaceutico`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE PHARMA (`_Medidas`)
- **01_Mercado_IQVIA:** **`Market Share %`** (manteniendo denominador de `Clase_ATC` vía `REMOVEFILTERS` en Marca), **`MAT (12M Móviles)`**, **`Evolution Index (EI)`** (`> 100` ganando share — `↑ bueno`), **`TRx % / NRx %`**, `NRx/TRx Ratio`.
- **02_SFE:** **`Reach / Cobertura %`** (`↑ bueno`), **`Frecuencia Promedio`**, **`Target Attainment %`**, **`Share of Voice (SOV %)`**.
- **03_SellIn_y_FEFO:** `Venta Neta Sell-In`, **`Ratio Sell-Out / Sell-In`**, **`Stock Riesgo Vencimiento < 6M ($ y %)`** (`LASTNONBLANK` — `↓ bueno`), **`Tasa Destrucción %`** (`↓ bueno`).
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_EvolutionIndex`, `fn_MAT_12M`, `fn_AlertaVencimientoFEFO_SVG`)** + **Simulador What-If** de ganancia de Market Share.

## 5. ERRORES SILENCIOSOS PROPIOS DE PHARMA (ADICIONALES A LOS 20 ESCUDOS)
1. `Market Share %` dando siempre `100%` al filtrar nuestra marca por no usar `REMOVEFILTERS(Dim_Producto[Marca], Dim_Producto[Es_Propio])` manteniendo `Clase_ATC`.
2. Confundir `Sell-In` (droguería) con `Sell-Out` (demanda real en farmacia — *channel stuffing*).
3. Evaluar productos estacionales sin ventana **`MAT 12M`**.
4. Sumar Stock por Lote FEFO entre meses (estrictamente **semi-aditivo**).
5. Sobrescribir Territorios/Bricks sin **SCD Tipo 2**.

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Visitadores ven su Brick; Gerentes Distrito su equipo; Gerentes Producto su Franquicia.
- **OLS:** Proteger `Rebates` confidenciales y costos de fabricación de moléculas.

## 7. ARQUITECTURA UX/UI PHARMA (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *molécula/hélice de ADN minimalista limpia, cápsula farmacéutica con trazos analíticos o laboratorio moderno* + íconos de molécula, receta y microscopio en tarjetas KPI.
- **Página 1 — Executive Pharma Market & MAT:** 5 tarjetas KPI (Sell-In Neto, Market Share %, Evolution Index, TRx/NRx Share %, Stock Riesgo <6M $) + Evolución **MAT 12M Propio vs Mercado** + Matriz Moléculas con **Micro-SVG** (EI respecto a 100).
- **Página 2 — SFE & Bricks:** **Mapa Azure Maps por Brick** + Scatter (`Reach %` vs `Target Attainment %`) + Visitas vs `NRx`.
- **Página 3 — Sell-In vs Sell-Out & FEFO:** Comparativa Sell-In vs Sell-Out + Semáforo de **Lotes Próximos a Vencer** (`<3m / 3-6m / 6-12m`) + Simulador What-If.
- **Páginas Ocultas:** **Report Page Tooltip** de Molécula/Brick + **Drill-Through** a *Detalle Lotes FEFO / Especialidades*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
