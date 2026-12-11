# PROYECTO POWER BI ENTERPRISE (2026): MARKETING DIGITAL, PAID MEDIA & AGENCIAS

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma omnicanal de **Performance Marketing, Lead Gen, Brand & Agencia de Medios** orientada a CMO, Paid Media Directors y Account Managers, respondiendo:
- ¿Cómo va el ritmo de consumo de presupuesto (**Budget Pacing %** vs días transcurridos) por cliente/plataforma?
- ¿Qué campañas/creatividades generan prospectos calificados (**CPL**, **CP-MQL**, **CP-SQL**, **Pipeline ROI**)?
- ¿Dónde existe **fatiga creativa** y cómo rinden SEO, Social Media y Email?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Paid Media (Google/Meta/LinkedIn/TikTok), Attribution (GA4/CRM) & Media Pacing**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA MARKETING & PAID MEDIA — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona cuentas Ads/GA4/CRM/Presupuestos verificando UTMs, multimoneda, métricas **no aditivas** (`Reach` y `Frequency`), atribución y calificación MQL/SQL; (3) Entrega matriz de viabilidad, inversión total exacta y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA MARKETING & PAID MEDIA)
- **Tablas de Hechos (`Fact_*`):** `Fact_PaidMedia_Diario` (Fecha × Cliente × Plataforma × Campaña × Creatividad), `Fact_Presupuesto_Medios`, `Fact_Leads_CRM_Atribucion`, `Fact_Organico_Social_SEO_Email`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (`Porcentaje_Mes_Transcurrido`), `Dim_Cliente_Cuenta` (RLS Multi-Tenant), `Dim_Plataforma_Canal`, `Dim_Campana_AdSet_Creatividad` (`URL_Preview_Creatividad`), `Dim_Geografia`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO (`_Medidas`)
- **01_Pacing:** `Inversión Media ($)`, `Presupuesto ($)`, **`% Ejecución`**, **`Índice de Pacing`** (`% Ejecución / % Mes Transcurrido`, óptimo `0.95–1.05`), **`Run-Rate Proyectado`**.
- **02_Eficiencia_y_Funnel:** `CPM`, `CTR %`, `CPC`, **`Hook Rate %`**, **`VTR %`**, **`CPL`** (`↓ bueno`), **`CP-MQL`**, **`CP-SQL`** (`↓ bueno`), **`Lead➔MQL %`**, **`MQL➔SQL %`**, **`Pipeline ROAS / ROI`** (`↑ bueno`).
- **03_Brand_y_Organico:** `Engagement Rate %`, `Email Open Rate %`, `CTOR %`, `Crecimiento Neto Seguidores`.
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_IndicePacing_Estado` y `fn_BarraPacing_SVG`)** + **Field Parameter** + **Simulador What-If Media Mix**.

## 5. ERRORES SILENCIOSOS PROPIOS DE MARKETING & PAID MEDIA (ADICIONALES A LOS 20 ESCUDOS)
1. **Sumar `Reach` (Alcance Único) o `Frequency`** entre días o plataformas (estrictamente **no aditivos**).
2. Calcular Pacing sobre 30 días fijos en vez de los días exactos del mes (`DAY(EOMONTH(...))`).
3. Mezclar Leads spam sin calificar con `MQL/SQL` verificados en el CRM.
4. Sumar conversiones duplicadas entre plataformas sin pesos de atribución.
5. No estandarizar monedas entre cuentas publicitarias antes de sumar Inversión/CPL.

## 6. SEGURIDAD (RLS / OLS — MULTI-CLIENTE EN AGENCIAS)
- **RLS Estricto Multi-Tenant:** Cada cliente de la agencia ve **exclusivamente** su `ID_Cliente_Cuenta`.
- **OLS:** Ocultar `Fee_Agencia` y márgenes internos a clientes externos.

## 7. ARQUITECTURA UX/UI MARKETING & PAID MEDIA (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *megáfono digital con ondas de datos, diana de targeting/atribución o tablero creativo social* + íconos de clic, objetivo y presupuesto en tarjetas KPI.
- **Página 1 — Executive Media & Budget Pacing:** 5 tarjetas KPI (Inversión vs Budget, Índice Pacing, MQL/SQL, CP-SQL, Pipeline ROI) + Matriz **Budget Pacing** con **Micro-SVG** + Evolución Inversión vs CPL.
- **Página 2 — Full-Funnel (Ads ➔ Lead ➔ MQL ➔ SQL ➔ Revenue):** Embudo comparado por Plataforma + Scatter (`Inversión` vs `CP-SQL`).
- **Página 3 — Creatividades, Fatiga & Orgánico:** Galería Top Creatividades (`Image URL`, Hook Rate %, CTR %, Alerta Fatiga) + SEO/Email + Simulador What-If.
- **Páginas Ocultas:** **Report Page Tooltip** de Campaña/Creatividad + **Drill-Through** a *Anuncios y Leads Atribuidos*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
