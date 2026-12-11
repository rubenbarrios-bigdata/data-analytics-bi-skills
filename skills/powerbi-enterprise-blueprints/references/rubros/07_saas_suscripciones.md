# PROYECTO POWER BI ENTERPRISE (2026): SAAS, SUSCRIPCIONES & PRODUCTO DIGITAL

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma de **SaaS Metrics & Product Analytics** para CEO, CFO, VP Product y Customer Success, respondiendo:
- ¿Cómo crece el ingreso recurrente (**MRR / ARR**) en el **MRR Waterfall** (`New + Expansion + Reactivation - Contraction - Churn`)?
- ¿Cuál es nuestra retención (**NRR**, **GRR**) y eficiencia (**Rule of 40**, **LTV/CAC**, **CAC Payback Months**)?
- ¿Dónde se activan, adoptan funciones (**DAU/MAU Stickiness**) o muestran riesgo de churn (*Health Score*) las cuentas?

**Roles:** Equipo Enterprise BI + **Especialista Senior en SaaS Finance (Subscriptions), Cohort Retention & Product Analytics**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA SAAS — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona Stripe/Chargebee/Zuora/CRM/Telemetría verificando normalización de contratos anuales a MRR, exclusión de facturas one-off de onboarding, fecha efectiva de baja y costos S&M/COGS SaaS; (3) Entrega matriz de viabilidad, MRR exacto al último mes cerrado y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA SAAS)
- **Tablas de Hechos (`Fact_*`):** `Fact_Suscripciones_MRR_Mensual` (**Semi-Aditiva** en MRR con columnas Waterfall), `Fact_Renovaciones_Contratos`, `Fact_Uso_Producto_Telemetria`, `Fact_Costos_Adquisicion_SM`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (`Mes_Cohorte`), `Dim_Cuenta` (`Segmento`, `Industria`, `CSM_Asignado`, `Mes_Cohorte_Alta`), `Dim_Plan_Precio`, `Dim_Motivo_Churn`, `Dim_Canal_Adquisicion`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE SAAS (`_Medidas`)
- **01_Ingresos_Recurrentes (Semi-Aditivo):** **`MRR Activo`** (`LASTNONBLANK`), **`ARR`** (`MRR * 12`), **`Net New MRR`**, **`ARPA`**, **`Quick Ratio SaaS`** (`> 4.0`).
- **02_Retencion_y_Churn:** **`Logo Churn %`** (`↓ bueno`), **`GRR %`** (tope 100%, `↑ bueno`), **`NRR / NDR %`** (`> 110%` clase mundial, `↑ bueno`).
- **03_Unit_Economics:** `CAC`, `Gross Margin SaaS %`, **`LTV`**, **`LTV/CAC`** (`>= 3.0x`), **`CAC Payback (Meses)`** (`↓ bueno`), **`Rule of 40`** (`>= 40%`).
- **04_Producto:** **`Stickiness (DAU/MAU %)`**, **`Trial-to-Paid %`**, **`ARR en Riesgo (Health Score < 60)`** (`↓ bueno`).
- **05_DAX_Avanzado_2026:** **DAX UDF (`fn_PaybackMeses` y `fn_HealthBadge_SVG`)** + **Simulador What-If** de ARR a 24 meses.

## 5. ERRORES SILENCIOSOS PROPIOS DE SAAS (ADICIONALES A LOS 20 ESCUDOS)
1. Sumar el `MRR` de 12 meses (el MRR es **estrictamente semi-aditivo**).
2. Mezclar ingresos únicos (implementación/consultoría) dentro del MRR/ARR.
3. Confundir `GRR` (tope 100%) con `NRR` (incluye expansión).
4. División por cero en `LTV` cuando el Churn mensual es 0% (aplicar piso mínimo documentado).
5. Contar renovaciones o cambios de ciclo mensual➔anual como Churn + New Logo.

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** CSMs ven su cartera asignada; Ejecutivos ven compañía global.
- **OLS:** Proteger `Gasto S&M`, `Gross Margin SaaS %` y `Rule of 40`.

## 7. ARQUITECTURA UX/UI SAAS (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *interfaz SaaS cloud flotante con gráficos, cohete/nube de crecimiento recurrente o nodos digitales conectados* + íconos de nube, renovación y usuario en tarjetas KPI.
- **Página 1 — SaaS Executive Boardroom:** 5 tarjetas KPI (ARR, Net New MRR, NRR %, GRR %, CAC Payback) + **MRR Waterfall mensual** + Evolución ARR & Rule of 40.
- **Página 2 — Cohortes de Retención:** Mapa de calor de Net Dollar Retention por Cohorte (`Mes 0` a `Mes +12`) + Análisis de Churn por Plan y Motivo.
- **Página 3 — Adopción Producto, Renovaciones & Health:** Calendario Renovaciones 90d (`ARR en Riesgo`) + Scatter (`Adopción %` vs `ARR`) + Simulador What-If ARR.
- **Páginas Ocultas:** **Report Page Tooltip** de Cuenta + **Drill-Through** a *Ficha 360° de Cliente SaaS*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
