---
name: powerbi-enterprise-blueprints
description: "Arquitectura Enterprise de Business Intelligence en Power BI (Estándar 2026): PBIP (TMDL UTF-8 sin BOM + PBIR GA), Power Query (M) con Query Folding, Esquema Estrella Kimball, VertiPaq/Direct Lake, DAX 2026 (UDFs, Calendar-Based TI, Calculation Groups, Window Functions), Escudo de 20 Errores Críticos Silenciosos, Diseño UX/UI 1920x1080 IBCS con Escala Tipográfica Mandatoria (>= 11 pt), Selector de Estilos Visuales e Ilustración Temática, Modos A/B/C (Local, Git, Microsoft Fabric CI/CD con fabric-cicd), Auditoría Blindada en Vivo y 28 Blueprints especializados por industria."
---

# Power BI Enterprise Blueprints & Metodología 2026 (1 Núcleo Maestro + 28 Rubros)

## Propósito y Alcance Operativo
Esta skill dota al agente de un **marco de ingeniería BI de nivel Enterprise (2026)** para diseñar, construir, auditar y desplegar soluciones profesionales en **Microsoft Power BI** (`.pbip`: **TMDL + PBIR GA**) y **Microsoft Fabric**, trabajando estrictamente por etapas con contrato de estado anti-amnesia (`PROJECT_STATE.md`) y logrando resultados visualmente impecables **desde la primera entrega ("Óptimo a la Primera")**.

---

## 1. Enrutamiento Obligatorio de Rubro (Progressive Disclosure)

> [!IMPORTANT]
> **REGLA DE CARGA DEL RUBRO:** Antes de iniciar la **Etapa 0** en cualquier proyecto de Power BI, identifica el rubro del cliente/dataset en la tabla siguiente y **lee obligatoriamente** su blueprint especializado en `./references/rubros/<archivo>.md` usando `read_file`. Así el modelo estrella, los KPIs/DAX, los errores silenciosos propios del dominio, el RLS y las páginas UX/UI serán 100% fieles al sector. Si el proyecto es agnóstico o híbrido, aplica directamente el **Núcleo Maestro v2.1** de este archivo (y combina los rubros que apliquen).

| # | Rubro / Industria | Archivo Blueprint (`references/rubros/`) | Enfoque Principal |
| :-: | :--- | :--- | :--- |
| 01 | **Retail & Consumo Masivo** | [01_retail_consumo_masivo.md](./references/rubros/01_retail_consumo_masivo.md) | LFL/Same-Store Sales, Margen Bruto, Ticket, OOS, GMROI, 4-4-5 |
| 02 | **E-commerce & Marketing Digital** | [02_ecommerce_marketing_digital.md](./references/rubros/02_ecommerce_marketing_digital.md) | MER/ROAS, CAC/LTV, Margen Contribución, Funnel GA4, Cohortes |
| 03 | **Finanzas, Contabilidad & FP&A** | [03_finanzas_contabilidad_fpa.md](./references/rubros/03_finanzas_contabilidad_fpa.md) | P&L IBCS, EBITDA, AC vs BU vs FC, Cash Flow, DSO/DPO, NIC 21 |
| 04 | **Recursos Humanos & People Analytics** | [04_recursos_humanos_people_analytics.md](./references/rubros/04_recursos_humanos_people_analytics.md) | Headcount/FTE, Rotación, Absentismo, ATS, k-anonymity `< 5`, RLS |
| 05 | **Supply Chain, Logística & Inventarios** | [05_supply_chain_logistica.md](./references/rubros/05_supply_chain_logistica.md) | OTIF, Fill Rate, DOH, SLOB, WAPE, Costo/Km, ABC-XYZ |
| 06 | **Ventas B2B & CRM (Pipeline)** | [06_ventas_b2b_crm.md](./references/rubros/06_ventas_b2b_crm.md) | Quota Attainment, Win Rate, Sales Velocity, Coverage, Slippage |
| 07 | **SaaS, Suscripciones & Producto Digital** | [07_saas_suscripciones.md](./references/rubros/07_saas_suscripciones.md) | MRR/ARR Waterfall, NRR/GRR, Rule of 40, Payback, Stickiness |
| 08 | **Manufactura & Operaciones Industriales** | [08_manufactura_produccion.md](./references/rubros/08_manufactura_produccion.md) | OEE ponderado, Downtime Pareto, MTBF/MTTR, Scrap/FPY, Turno Noche |
| 09 | **Salud, Clínicas & Hospitales** | [09_salud_clinicas_hospitales.md](./references/rubros/09_salud_clinicas_hospitales.md) | Ocupación Camas (Events in Progress), ALOS, Triage, Reingresos, PHI |
| 10 | **Banca, Seguros & Fintech** | [10_banca_seguros_fintech.md](./references/rubros/10_banca_seguros_fintech.md) | NPL/PAR30, Vintage, IFRS 9, Loss/Combined Ratio, Fraude/TPV |
| 11 | **Proyectos, PMO & Servicios Profesionales** | [11_proyectos_pmo_servicios.md](./references/rubros/11_proyectos_pmo_servicios.md) | EVM (CPI, SPI, EAC, Curva S), Billable Utilization, Realization |
| 12 | **Inmobiliaria, Construcción & Real Estate** | [12_inmobiliaria_construccion_real_estate.md](./references/rubros/12_inmobiliaria_construccion_real_estate.md) | Absorción, Precio/m², Avance Físico vs Financiero, NOI, Cap Rate, WALT |
| 13 | **IT, Ciberseguridad & Cloud FinOps** | [13_it_ciberseguridad_finops.md](./references/rubros/13_it_ciberseguridad_finops.md) | SLA ITSM, MTTR, Backlog, Cloud Amortizado FOCUS, Uptime, CVEs |
| 14 | **Agroindustria & Agronegocios (AgTech)** | [14_agroindustria_agtech.md](./references/rubros/14_agroindustria_agtech.md) | Campañas Agrícolas, Rinde Ton/Ha, Margen Bruto/Ha, Indiferencia, GIS |
| 15 | **Energía, Oil & Gas y Utilities** | [15_energia_oil_gas_utilities.md](./references/rubros/15_energia_oil_gas_utilities.md) | BOED, Lifting Cost, Factor Capacidad MWh, SAIDI/SAIFI, HSE TRIR |
| 16 | **Telecomunicaciones (Telco)** | [16_telecomunicaciones_telco.md](./references/rubros/16_telecomunicaciones_telco.md) | Parque RGU, Net Adds, ARPU, Churn, Portabilidad, Calidad Red NOC |
| 17 | **Educación & EdTech** | [17_educacion_edtech.md](./references/rubros/17_educacion_edtech.md) | Estudiantes Únicos, Retención Cohortes, Deserción, Completion, NPS |
| 18 | **Turismo, Hotelería & Gastronomía** | [18_turismo_hoteleria_gastronomia.md](./references/rubros/18_turismo_hoteleria_gastronomia.md) | USALI: OCC %, ADR, RevPAR/Net RevPAR, OTB, Food Cost, RevPASH |
| 19 | **Marketing Digital, Paid Media & Agencias** | [19_marketing_digital_paid_media.md](./references/rubros/19_marketing_digital_paid_media.md) | Budget Pacing, CPL/CP-SQL, Multi-Touch, Fatiga Creativa, RLS Agencia |
| 20 | **Deportes & Sports Analytics** | [20_deportes_sports_analytics.md](./references/rubros/20_deportes_sports_analytics.md) | xG/xA per 90, Percentiles Scouting, Shot Maps X-Y, ACWR, Matchday |
| 21 | **Cine, Medios, Entretenimiento & Streaming** | [21_cine_medios_streaming.md](./references/rubros/21_cine_medios_streaming.md) | Box Office (Semana Jue-Mié), PSA, Per Cap Candy, Watch Time, eCPM |
| 22 | **Atención al Cliente & Contact Center (CX)** | [22_contact_center_cx.md](./references/rubros/22_contact_center_cx.md) | SLA 80/20, ASA, AHT `mm:ss`, Abandono, FCR, WFM, NPS/CSAT/CES |
| 23 | **Transporte, Flotas & Concesiones Viales** | [23_transporte_flotas_concesiones.md](./references/rubros/23_transporte_flotas_concesiones.md) | TMDA, Peajes/Telepeaje, Hora Pico, $/Km, Km/L, OTP, Seguridad Vial |
| 24 | **ESG, Sostenibilidad & Huella de Carbono** | [24_esg_sostenibilidad_carbono.md](./references/rubros/24_esg_sostenibilidad_carbono.md) | Scope 1-2-3 ($tCO_2e$), Location vs Market, SBTi Net-Zero, CSRD/GRI |
| 25 | **Sector Público, Gobierno & ONG** | [25_sector_publico_gobierno_ong.md](./references/rubros/25_sector_publico_gobierno_ong.md) | Crédito➔Devengado➔Pagado, Licitaciones, GIS, Beneficiarios Únicos |
| 26 | **Legal, Compliance, Auditoría & GRC** | [26_legal_compliance_grc.md](./references/rubros/26_legal_compliance_grc.md) | Contingencias NIC 37, Matriz Riesgo 5×5, Preaviso Contratos, Auditoría |
| 27 | **Industria Farmacéutica & Life Sciences** | [27_farmaceutica_life_sciences.md](./references/rubros/27_farmaceutica_life_sciences.md) | Market Share IQVIA, MAT 12M, Evolution Index, SFE Reach, FEFO Lotes |
| 28 | **Minería & Recursos Naturales** | [28_mineria_recursos_naturales.md](./references/rubros/28_mineria_recursos_naturales.md) | TMS, Ley Ponderada, Recuperación %, ASARCO, C1/AISC, TRIFR |

---

## 2. Selector Obligatorio de Perfil, Estilo Visual e Ilustración (Etapa 0)

Antes de escribir código o diseñar, **siempre confirma con el usuario** estas 3 decisiones:

### 2.1. Perfil Técnico / DevOps (`SCOPE PROFILE`)
- **MODO A — Analítico Local / Desktop (`.pbip` o `.pbix`):** Etapas 0–5, 7 y 8. **Omite limpiamente la Etapa 6** (Fabric/CI-CD).
- **MODO B — Profesional Versionado (`.pbip` + Git):** Igual que Modo A + `.pbip` (TMDL + PBIR), `.gitignore` y Git Flow (`feature/* ➔ develop ➔ main`).
- **MODO C — Enterprise Completo (PBIP + Git + CI/CD + Microsoft Fabric):** Activa Etapas 0–8 completas (Medallion, Direct Lake, Thin Reports, `fabric-cicd` / Variable Libraries / `parameter.yml`, Deployment Pipelines `DEV ➔ TEST ➔ PROD`, Azure DevOps/GitHub Actions y Service Principals Entra ID).

### 2.2. Dirección de Arte Data App Proactiva (Integración Automática con Skill 11: `powerbi-data-app-design-system`)
> [!IMPORTANT]
> **LA IA ELIGE Y PROPONE PRIMERO:** En la Etapa 0, carga automáticamente `powerbi-data-app-design-system` (`SKILL.md`). En lugar de interrogar al usuario sobre colores o tipos de gráfico, **elige automáticamente el mejor de los 6 Arquetipos Data App** según el rubro y los datos reales (`01_atlas_dark`, `02_tabsales_light`, `03_planning_ibcs_navy`, `04_teal_sidebar`, `05_hero_split` o `06_obsidian_telemetry`), selecciona la paleta WCAG 60–30–10 y los visuales óptimos (**100% Power BI Nativo + DAX SVG por defecto**; `HTML Content`/`Deneb` solo si el usuario lo pide), genera la **vista previa HD `1920×1080` PNG** con `generate_data_app_chassis.py` y presenta esa recomendación cerrada para que el usuario solo confirme con un *"Aprobado"* (o ajuste algún detalle si lo desea).
> *(Si el proyecto requiere una variante personalizada o marca propia fuera de los 6 Arquetipos Data App, siguen disponibles los 3 temas base WCAG en `./examples/` o una paleta Brand Custom).*

### 2.3. Ilustración Temática del Rubro e Íconos KPI (Opcional)
- **Opción 1 — Con Ilustración Temática (Product-Grade UI):** Pregunta al usuario si desea incluir una ilustración vectorial/3D limpia acorde al rubro integrada en la barra lateral o cabecera **dentro de un único fondo de página `1920×1080` (SVG/PNG)** (para no sumar visuales extra) + íconos lineales sutiles en tarjetas KPI.
- **Opción 2 — Minimalista Corporativo Estricto (IBCS Puro):** Cero ilustraciones; máxima densidad ejecutiva.

---

## 3. Protocolo Anti-Amnesia entre Etapas (`PROJECT_STATE.md`)

Para evitar retrocesos y consumo innecesario de tokens:
1. Al cerrar **cada etapa**, actualiza `PROJECT_STATE.md` con decisiones congeladas: Perfil activo (`Modo`, `Estilo`, `Ilustración`), fuentes y **totales de control exactos**, tablas (`Fact_*`, `Dim_*`, `Dim_Calendario`, `Dim_Hora`, `_Medidas`), llaves `1:*`, medidas DAX, paleta hex, coordenadas `1920×1080`, páginas, Tooltips, Drill-Through y roles RLS/OLS.
2. Al iniciar la siguiente etapa, lee `PROJECT_STATE.md` como única fuente de verdad sin alterar identificadores aprobados.

---

## 4. Etapa 0 Obligatoria: Auditoría de Capacidades, Permisos y Fuentes (⛔ STOP & WAIT)

**ANTES DE CREAR O MODIFICAR CUALQUIER ARCHIVO:**
1. Verifica con evidencia real tus herramientas/MCPs (acceso a fuentes, escritura `.pbip`/`.tmdl`/`.pbir`, `msmdsrv.exe` local, BPA, Git/Fabric).
2. Verifica permisos reales (**solo lectura** en BD de origen, escritura local en `.pbip`).
3. Perfila fuentes reales: tablas, filas, columnas, tipos, granularidad exacta (qué representa 1 fila), nulos, duplicados, huérfanos, rango temporal y **totales de control base**. Nunca inventes columnas.
4. Entrega la **Matriz de Viabilidad** (`DISPONIBLE` / `DISPONIBLE CON LIMITACIONES` / `NO DISPONIBLE` / `PENDIENTE DE VERIFICACIÓN`), propone arquitectura + plan de etapas (1–8) y solicita confirmación de `Modo A/B/C`, `Estilo A/B/C/D` e `Ilustración Sí/No`.
5. **⛔ DETENTE AQUÍ** hasta recibir autorización expresa del usuario.

---

## 5. Ingeniería de Datos, Modelado Dimensional, TMDL y DAX 2026

- **Origen y Power Query (M):** Vistas SQL gobernadas (`CREATE VIEW` en BD o Fabric SQL Analytics Endpoint), Medallion (`Bronze ➔ Silver ➔ Gold`), CTEs, `NOT EXISTS`, fechas **SARGable**, parámetros M (`pServer`, `pDatabase`, `RangeStart`, `RangeEnd`), grupos (`01_Parametros`, `02_Staging [Enable Load=false]`, `03_Dimensiones`, `04_Hechos`), **Query Folding** verificado, `UPPER/TRIM` antes de deduplicar, fechas convertidas a `Date` puro.
- **Storage Mode:** Justificar **Direct Lake** (Fabric), **Import + Actualización Incremental** o **DirectQuery/Compuesto**; evaluar **Thin Reports** en entornos Enterprise.
- **Esquema Estrella & VertiPaq (TMDL GA):** Granularidad única por `Fact_*`, relaciones `1:*` unidireccionales por `Int64`, **`Dim_Calendario` marcada como `Mark as Date Table`** (con soporte **Calendar-Based Time Intelligence DAX 2026** para calendarios 4-4-5, fiscales, semana de cine Jue–Mié, campañas agrícolas y `TOTALWTD`), **`Dim_Hora`** cuando haya análisis intradía, **SCD Tipo 2** y tablas de factores/conversión cuando existan tarifas, monedas, unidades físicas o factores de emisión.
- **Reglas TMDL:** **UTF-8 sin BOM**, medidas multilínea con exactamente tres comillas invertidas (```` ``` ````), indentación `\t`, `discourageImplicitMeasures: true`, **Auto Date/Time desactivado**, **`Fixed Decimal (Currency)`** para todo dinero y descripciones **Prep Data for AI (Copilot & Fabric Data Agents)**.
- **DAX 2026 (`_Medidas` + Display Folders):** `VAR/RETURN`, `DIVIDE`, `KEEPFILTERS`, **DAX UDFs (`FUNCTION`)**, patrón ***Events in Progress***, **Calculation Groups** con `Precedence` y protección `NOT ISSELECTEDMEASURE`, **Dynamic Format Strings**, **Field Parameters**, funciones **Window DAX** (`WINDOW`, `OFFSET`, `INDEX`, `RANK`) y **Visual Calculations**.
- **Seguridad & Gobierno:** **RLS** estático/dinámico (`USERPRINCIPALNAME()`) probado con *View As Role*, **OLS**, anonimización PII (y `k-anonymity < 5` en RRHH/Salud/Educación/Sector Público) y **Translytical Task Flows** opcional en Modo C.

---

## 6. 🛡️ Escudo Integral de 20 Errores Críticos Silenciosos

Consulta el detalle completo y checklist ejecutable en [20_escudos_errores_silenciosos.md](./references/20_escudos_errores_silenciosos.md). Resumen mandatorio:
1. Case-insensitivity PQ vs VertiPaq (`UPPER/TRIM` antes de deduplicar).
2. Fechas con hora oculta (`DateTime` ➔ `Date` puro + `Dim_Hora`).
3. Tipos `Double` en dinero ➔ usar `Fixed Decimal (Currency)`.
4. Query Folding roto / filtros no-SARGable.
5. Integridad referencial rota (fila `(Blank)` fantasma ➔ clave `-1 "Sin Asignar"`).
6. Double Counting (Cabecera vs Detalle) y granularidades mezcladas (`ISINSCOPE`).
7. Falta de `Mark as Date Table` (especialmente con `DateKey` entero).
8. `Auto Date/Time` activo y columnas basura de alta cardinalidad en VertiPaq.
9. TMDL guardado con UTF-8 BOM o sintaxis multilínea inválida.
10. Direct Lake fallback silencioso a DirectQuery *(Modo C)*.
11. Transición de contexto accidental (`CALCULATE` dentro de `SUMX` sin clave única).
12. Trampa de `USERELATIONSHIP` + `CROSSFILTER` (cortar filtros o rutas ambiguas).
13. `CALCULATE` pisando slicers del usuario (usar `KEEPFILTERS`).
14. `FILTER(Fact_*, ...)` filtrando tablas enteras (*Table Expansion*).
15. Explosión *Dense vs Sparse* por `+ 0` o `COALESCE(..., 0)` en matrices.
16. Totales de matriz no aditivos que no suman (`SUMX(VALUES(...), [Medida])`).
17. Períodos incompletos en YoY / MoM (exigir lógica *To-Date* dinámica).
18. Suma errónea de métricas semi-aditivas (Stock, Saldos, Headcount, Cartera, MRR).
19. `Sort By Column` olvidada en `REMOVEFILTERS` + bug de cálculos dentro de `SUMMARIZE`.
20. Precedencia de Calculation Groups + Bookmarks con `Data` activo en UI + validación RLS.

---

## 7. Diseño UX/UI "Óptimo a la Primera" (Canvas 1920×1080 & Escala Tipográfica `>= 11 pt`)

- **Canvas 1920×1080 px**, margen 20 px, gutters 16–20 px, regla **60–30–10**, contraste **WCAG AA ≥ 4.5:1**, máximo **4 a 6 visuales analíticos** por página (además de KPIs), fondo único `1920×1080` (SVG/PNG liviano), estándar **IBCS** + ***Action Titles* dinámicos en DAX**, **Pirámide Invertida**, *New Card Visual* con *Trend Charts* (o Tarjetas DAX HTML/SVG + 3D Dual Flip), *New List Slicer (GA)* / *Button Slicer*, **Micro-SVG** en matrices, panel de filtros colapsable y botón de ayuda `?` con Bookmarks (`Data` desactivado), botón Reset (`Data` activado), *Report Page Tooltips*, *Drill-Through*, *What-If* y *Mobile Layout*.

### 📏 Escala Tipográfica Mandatoria (Piso Absoluto: PROHIBIDO `fontSize < 11`)
| Elemento Visual | Tamaño (`pt`) | Regla |
| :--- | :---: | :--- |
| **Título Principal del Dashboard (Header)** | **24 – 28 pt** | Bold, 1 línea limpia |
| **Subtítulo / Período Activo** | **13 – 15 pt** | Regular/Semibold |
| **Valor Principal Tarjeta KPI (Callout)** | **32 – 42 pt** | Bold, compacto (`$4.2M`), cero `...` |
| **Etiqueta KPI / Encabezado de Filtro (`Slicer Header`)** | **13 – 15 pt** | Semibold / Bold claro |
| **Sub-métricas / Reference Labels (Δ% YoY, Meta)** | **12 – 14 pt** | Semibold con flecha `▲`/`▼` |
| **Título de Gráfico (*Action Title*)** | **15 – 17 pt** | Bold, alineado izquierda |
| **Subtítulo de Gráfico / Leyendas / Data Labels / Opciones Slicer** | **12 – 13 pt** | Alto contraste, sin solapamiento |
| **Ejes X e Y / Notas al pie / Fecha Actualización** | **11 – 12 pt** | **Piso absoluto: 11 pt** (títulos de eje 12–13 pt) |
| **Tablas y Matrices (Header / Valores / Totales)** | **13 / 12 / 13 pt** | `rowPadding >= 6px`, números a la derecha |
| **Report Page Tooltips** | **14 pt / 12–13 pt** | Lienzo `380×240 px` |

---

## 8. Ejecución Secuencial por Etapas (0 a 8) y Auditoría Blindada

Avanza estrictamente una etapa por vez (al cerrar cada etapa: **verifica ➔ actualiza `PROJECT_STATE.md` ➔ pide confirmación**):
- **Etapa 0:** Auditoría de capacidades, permisos, fuentes, totales de control, matriz de viabilidad y confirmación de Modo/Estilo/Ilustración (**⛔ STOP & WAIT**).
- **Etapa 1:** Perfilado de calidad de datos, definición de negocio y Catálogo de KPIs.
- **Etapa 2:** Origen (Vistas SQL/Fabric), Power Query (M), parametrización, Query Folding y Storage Mode.
- **Etapa 3:** Modelo Semántico en Esquema Estrella (`.SemanticModel` TMDL UTF-8 sin BOM, `Dim_Calendario`/`Dim_Hora`, SCD Tipo 2, VertiPaq, Prep Data for AI).
- **Etapa 4:** Ingeniería DAX 2026 (`_Medidas`, UDFs, Calculation Groups, Field Parameters, Window Functions, 20 Escudos) y RLS/OLS.
- **Etapa 5:** Design System Data App vía `powerbi-data-app-design-system` (`Theme.json` WCAG `>= 11 pt` + chasis sincronizado `1920×1080` y `layout_grid.json` vía `generate_data_app_chassis.py`), páginas PBIR basadas en *Golden Templates*, tarjetas KPI con sparklines/deltas, gráficos sin ruido visual, biblioteca **DAX Micro-SVG** (`ImageUrl`), filtros en pills, Bookmarks, Tooltips y Drill-Through.
- **Etapa 6 *(Solo Modos B y C)*:** DevOps PBIP, Git Flow, CI/CD YAML + BPA, `fabric-cicd` / Variable Libraries / Deployment Pipelines (`DEV ➔ TEST ➔ PROD`). *(Omitida limpiamente en Modo A).*
- **Etapa 7 — Auditoría Blindada en Vivo:** Reconciliación matemática vía `msmdsrv.exe`/DAX Studio, validación de los 20 Escudos + errores propios del rubro, BPA, VertiPaq Analyzer, Performance Analyzer (<2s), prueba RLS y ejecución obligatoria del auditor integral **`audit_data_app_pbir.py`** (contraste WCAG 2.1, colisiones geométricas PBIR, títulos genéricos, tipografía `>= 11 pt`, TMDL sin BOM + inspección visual de `audit_wireframe.png`) junto con [audit_pbir_typography_and_tmdl.py](./scripts/audit_pbir_typography_and_tmdl.py).
- **Etapa 8:** Documentación final (Diccionario de Datos, Catálogo DAX, Guía de Operación) y entrega.
