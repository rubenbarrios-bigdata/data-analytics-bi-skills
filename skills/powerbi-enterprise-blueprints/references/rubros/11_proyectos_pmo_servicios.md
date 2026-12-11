# PROYECTO POWER BI ENTERPRISE (2026): GESTIÓN DE PROYECTOS, PMO & SERVICIOS PROFESIONALES

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma ejecutiva de **PMO y Consultoría / Servicios Profesionales** orientada a Director de PMO, Socios y Project Managers, respondiendo:
- ¿Qué proyectos están en plazo y presupuesto bajo **Earned Value Management — EVM (`CPI`, `SPI`, `EAC`, `VAC`)**?
- ¿Cuál es la **Utilización Facturable (`Billable Utilization %`)** y **Realization Rate %** de los recursos?
- ¿Qué hitos críticos y riesgos amenazan la rentabilidad (**Fixed Price vs T&M**)?

**Roles:** Equipo Enterprise BI + **Director de PMO Senior (PMP / EVM) & Consultor de Servicios Profesionales**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA PMO / PROYECTOS — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona Jira/Azure Boards/MS Project/Primavera/Timesheets verificando líneas base (`Baseline`), distinción entre datos EVM *acumulados* vs *incrementales*, capacidad neta vs bruta, tarifas internas (**SCD Tipo 2**) y modalidad contractual; (3) Entrega matriz de viabilidad, presupuesto/horas de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA PMO)
- **Tablas de Hechos (`Fact_*`):** `Fact_Avance_EVM_Mensual` (`PV`, `EV`, `AC`, `BAC`, `Avance_Fisico_Pct`), `Fact_Horas_Timesheets` (facturables vs no facturables), `Fact_Capacidad_Recursos`, `Fact_Hitos_y_Riesgos`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario`, `Dim_Proyecto` (`Tipo_Contrato`, `PM`, `Baseline`), `Dim_Recurso` (**SCD Tipo 2**), `Dim_Fase_WBS`, `Dim_Cliente`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE PMO (`_Medidas`)
- **01_EVM:** `BAC`, `PV`, `EV`, `AC`, **`CPI`** (`EV/AC >= 1.0` — `↑ bueno`), **`SPI`** (`EV/PV >= 1.0` — `↑ bueno`), `CV`, `SV`, **`EAC`** (`BAC/CPI`), **`VAC`** (`BAC - EAC`).
- **02_Utilizacion_Servicios:** **`Billable Utilization %`** (meta 75%–85% — `↑ bueno`), **`Realization Rate %`** (`↑ bueno`), **`Horas Overrun %`** (`↓ bueno`).
- **03_Rentabilidad_y_Entrega:** **`Margen Proyecto $ y %`**, **`% Hitos a Tiempo`**, **`Proyectos en Rojo`**, **`Exposición de Riesgo Ponderado ($)`**.
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_SemaforoEVM_SVG` y `fn_EAC_Proyectado`)** + **Curva S (S-Curve)** + **Simulador What-If** de Tarifa/Utilización.

## 5. ERRORES SILENCIOSOS PROPIOS DE PMO (ADICIONALES A LOS 20 ESCUDOS)
1. Sumar `BAC`, `EV` o `PV` acumulados a través de meses (auditar si son semi-aditivos).
2. Promediar `CPI` y `SPI` sin ponderar por tamaño de proyecto (usar siempre `DIVIDE(SUM(EV), SUM(AC))`).
3. Confundir Capacidad Bruta vs Neta (licencias/feriados) en `Utilización %`.
4. Sobrescribir el costo hora del consultor sin **SCD Tipo 2** alterando márgenes cerrados.
5. Confundir `% Consumo Presupuestario (AC/BAC)` con `% Avance Físico (EV/BAC)` en Fixed Price.

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** PMs ven sus proyectos; Directores de Práctica ven su cartera.
- **OLS:** Ocultar `Costo_Hora_Interno` y márgenes a clientes o perfiles junior.

## 7. ARQUITECTURA UX/UI PMO (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *diagrama Gantt/roadmap moderno, equipo ágil frente a tablero o brújula estratégica minimalista* + íconos de calendario, hito y reloj en tarjetas KPI.
- **Página 1 — Executive Portfolio & EVM Health:** 5 tarjetas KPI (Proyectos Activos, CPI, SPI, Margen %, Utilización %) + **Curva S (PV vs EV vs AC vs EAC)** + **Cuadrante EVM (`SPI` vs `CPI`)**.
- **Página 2 — Rentabilidad & Recursos:** Matriz Prácticas/Consultores con **Micro-SVG** + Fixed Price vs T&M + Simulador What-If.
- **Página 3 — Hitos & Riesgos:** Matriz de Calor de Riesgos (`Probabilidad × Impacto`) + Hitos Críticos con desviación en días.
- **Páginas Ocultas:** **Report Page Tooltip** de Proyecto + **Drill-Through** a *Ficha Integral de Proyecto (Curva S individual + WBS)*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
