# PROYECTO POWER BI ENTERPRISE (2026): IT, INFRAESTRUCTURA, CIBERSEGURIDAD & SERVICE DESK (ITSM / CLOUD FINOPS)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma integral de **IT Management, ITSM, Ciberseguridad y Cloud FinOps** para CIO, CISO, Infraestructura y Service Desk, respondiendo:
- **ITSM:** ¿Cumplimos el **SLA %**, cuál es nuestro **MTTR / MTTA**, **Backlog** vivo y **FCR %**?
- **Cloud FinOps (Azure / AWS / GCP — FOCUS):** ¿Cómo evoluciona el **Gasto Cloud Amortizado** vs presupuesto, recursos ociosos, *Untagged Spend* y cobertura **RI/CUD**?
- **Uptime & SecOps:** ¿Cuál es nuestro **Uptime %** de servicios críticos, vulnerabilidades críticas (**CVE**) abiertas y **MTTD / MTTC**?

**Roles:** Equipo Enterprise BI + **Arquitecto Senior en ITSM (ITIL v4), Cloud FinOps (FOCUS Standard) & Ciberseguridad (SOC / SecOps)**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA IT / FINOPS / SECOPS — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona ServiceNow/JSM/Billing Cloud FOCUS/SIEM/Monitor verificando SLA en horas hábiles vs 24×7 (exclusión *On Hold*), patrón *Events in Progress* para Backlog, `Costo Amortizado` vs `Facturado`, etiquetas `Tags` y snapshots de vulnerabilidades; (3) Entrega matriz de viabilidad, tickets y gasto cloud de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA IT & FINOPS)
- **Tablas de Hechos (`Fact_*`):** `Fact_Tickets_ITSM` (*Events in Progress* + `Minutos_Resolucion_Netos`), `Fact_Cloud_FinOps_Billing` (`Costo_Facturado`, `Costo_Amortizado`, `Costo_Lista_OnDemand`, `Tiene_Tag`, `Es_Ocioso`), `Fact_Disponibilidad_Uptime`, `Fact_Vulnerabilidades_SecOps` (**Semi-Aditiva**).
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario`, `Dim_Hora`, `Dim_Servicio_Aplicacion`, `Dim_Grupo_Resolutor`, `Dim_Categoria_ITSM`, `Dim_Cloud_Proyecto_Tag`, `Dim_Severidad_Prioridad`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE IT (`_Medidas`)
- **01_ITSM:** `Tickets Creados/Resueltos`, **`Backlog Abierto`** (*Events in Progress* — `↓ bueno`), **`Cumplimiento SLA %`** (`↑ bueno`), **`FCR %`**, **`Tasa Reapertura %`** (`↓ bueno`), **`MTTR / MTTA`** (`hh:mm` vía UDF — `↓ bueno`).
- **02_Cloud_FinOps:** **`Gasto Cloud Amortizado ($)`** vs Budget (`↓ bueno`), **`ESR % (Effective Savings Rate)`** (`↑ bueno`), **`Cobertura RI/CUD %`**, **`% Untagged Spend`** (`↓ bueno`), **`Ahorro Recursos Ociosos ($)`**.
- **03_Uptime_y_SecOps:** **`Uptime %`** (`0.000%` — `↑ bueno`), `Incidentes P1` (`↓ bueno`), **`CVEs Críticas Abiertas`** (`LASTNONBLANK` — `↓ bueno`), **`MTTD / MTTC`** (`↓ bueno`).
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_Minutos_A_DDHHMM` y `fn_BadgeSLA_SVG`)** + **Simulador What-If Cloud FinOps**.

## 5. ERRORES SILENCIOSOS PROPIOS DE IT / FINOPS / SECOPS (ADICIONALES A LOS 20 ESCUDOS)
1. Calcular `MTTR` por resta simple incluyendo fines de semana y tiempo *On Hold*.
2. Usar `Costo Facturado` en vez de **`Costo Amortizado`** (distorsiona reservas prepagas).
3. Promediar `Uptime %` en vez de calcular `1 - DIVIDE(SUM(Min_Caida), SUM(Min_Totales))`.
4. Sumar vulnerabilidades de escaneos semanales sucesivos (estrictamente **semi-aditiva**).
5. Medir Backlog solo por `Fecha_Creacion` en lugar de *Events in Progress*.

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Squads/Productos ven sus servicios y costos cloud; SOC ve CVEs completas.
- **OLS:** Ocultar detalles técnicos explotables de CVEs (IPs internas/endpoints) a usuarios fuera de Ciberseguridad.

## 7. ARQUITECTURA UX/UI IT / FINOPS / SECOPS (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *servidores cloud conectados, escudo de ciberseguridad digital o mesa de ayuda/terminal tecnológica* + íconos de nube, escudo y reloj SLA en tarjetas KPI.
- **Página 1 — CIO Executive Command Center:** 5 tarjetas KPI (Uptime %, SLA %, Gasto Cloud Amortizado, Backlog Abierto, CVEs Críticas) + Gasto Cloud vs Budget + Inflow/Outflow/Backlog de Tickets.
- **Página 2 — ITSM & Service Desk:** Matriz Grupos Resolutores con **Micro-SVG** + Heatmap `Día × Dim_Hora` + Pareto de Fallas.
- **Página 3 — Cloud FinOps & SecOps:** Costo por Proveedor/Ambiente + Alerta Untagged/Ociosos + Simulador What-If FinOps + Vulnerabilidades por Severidad y Antigüedad.
- **Páginas Ocultas:** **Report Page Tooltip** de Servicio/Proyecto + **Drill-Through** a *Tickets Fuera de SLA / Recursos Ociosos*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
