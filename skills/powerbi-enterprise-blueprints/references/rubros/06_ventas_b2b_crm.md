# PROYECTO POWER BI ENTERPRISE (2026): VENTAS B2B & CRM (PIPELINE COMERCIAL)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una solución de **Revenue Operations (RevOps) y Gestión Comercial B2B** orientada a VP of Sales, Gerentes Comerciales y Account Executives, respondiendo:
- ¿Cuánto cerramos frente a la **Cuota Comercial (Quota Attainment %)** y cuál es nuestra **Cobertura de Pipeline**?
- ¿Cuál es nuestro **Win Rate %**, **Ciclo de Venta (Sales Cycle)**, **ACV Promedio** y **Sales Velocity**?
- ¿Qué deals están estancados (*Stalled / Past-Due*) y por qué perdemos frente a la competencia?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Revenue Operations (RevOps), CRM (Salesforce/HubSpot/Dynamics) & Forecasting Comercial**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA VENTAS B2B / CRM — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona `Opportunities`, `Stage History`, `Accounts`, `Activities` y `Quotas` verificando fechas clave, estados Won/Lost/Open, probabilidades y disponibilidad de snapshots históricos; (3) Entrega matriz de viabilidad, totales de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA B2B / CRM)
- **Tablas de Hechos (`Fact_*`):** `Fact_Oportunidades` (1 deal), `Fact_Pipeline_Snapshots` (foto semanal/mensual para *Pipeline Waterfall*), `Fact_Cuotas_Comerciales` (Mes/Q × Vendedor), `Fact_Actividades_CRM`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (`USERELATIONSHIP` para `Fecha_Cierre_Real`, `Fecha_Creacion`, `Fecha_Cierre_Estimada`), `Dim_Vendedor` (**SCD Tipo 2**), `Dim_Cuenta_Cliente`, `Dim_Etapa_Pipeline`, `Dim_Origen_Lead`, `Dim_Motivo_Perdida`, `Dim_Competidor`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE VENTAS B2B (`_Medidas`)
- **01_Resultados_y_Cuotas:** **`Closed Won ($)`**, `Cuota ($)`, **`Quota Attainment %`** (`↑ bueno`), `Gap to Quota ($)`, `New Business` vs `Expansion` vs `Renewals`.
- **02_Pipeline_y_Forecast:** **`Pipeline Abierto ($)`**, **`Pipeline Ponderado ($)`**, **`Pipeline Coverage Ratio`** (`>= 3.0x`), **`Deals Estancados > 30d`** (`↓ bueno`), **`Slippage Rate %`** (`↓ bueno`).
- **03_Conversion_y_Velocidad:** **`Win Rate %`** (`Closed Won / (Won + Lost)` — `↑ bueno`), **`ACV Promedio`**, **`Sales Cycle Days`** (`↓ bueno`), **`Sales Velocity ($/día)`**.
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_SalesVelocity` y `fn_RiesgoDeal_SVG`)** + **Simulador What-If** variando `Win Rate` y `Sales Cycle`.

## 5. ERRORES SILENCIOSOS PROPIOS DE VENTAS B2B / CRM (ADICIONALES A LOS 20 ESCUDOS)
1. Incluir oportunidades `Open` en el denominador de `Win Rate %` (usar estrictamente `Won + Lost`).
2. Mezclar `Fecha_Creacion`, `Fecha_Cierre_Estimada` y `Fecha_Cierre_Real` sin `USERELATIONSHIP` explícito.
3. Analizar evolución histórica del Pipeline sin tabla de Snapshots.
4. Doble conteo de Cuotas mensuales en granularidad diaria (controlar con `ISINSCOPE`).
5. Mezclar deals *Past-Due* (fecha estimada vencida) dentro del forecast confiable.

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico (`USERPRINCIPALNAME()`):** Cada Ejecutivo ve sus oportunidades/cuota; Gerentes ven su equipo; VP Sales ve consolidado total.
- **OLS:** Ocultar márgenes o comisiones individuales entre pares.

## 7. ARQUITECTURA UX/UI VENTAS B2B (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *ejecutivos cerrando acuerdo comercial, embudo de ventas geométrico estilizado o gráfico de crecimiento con maletín corporativo* + íconos de diana, embudo y trofeo en tarjetas KPI.
- **Página 1 — Executive RevOps & Forecast:** 5 tarjetas KPI (Closed Won vs Cuota %, Pipeline & Coverage x, Win Rate %, Sales Cycle, Sales Velocity) + Barras Apiladas IBCS (`Won + Commit + Best Case` vs Cuota) + Embudo CRM.
- **Página 2 — Desempeño del Equipo & Territorios:** Ranking de Ejecutivos con **Micro-SVG** (cuota %, Win Rate, ACV, Coverage) + Matriz Segmento × Industria + Simulador What-If.
- **Página 3 — Salud del Pipeline & Pérdidas:** Cascada de Pipeline + Motivos de Pérdida/Competidores + Alerta de Deals Estancados / Past-Due.
- **Páginas Ocultas:** **Report Page Tooltip** de Vendedor/Cuenta + **Drill-Through** a *Ficha Integral de Cuenta / Oportunidad*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
