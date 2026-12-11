# PROYECTO POWER BI ENTERPRISE (2026): ENERGÍA, OIL & GAS Y UTILITIES

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una solución analítica para **Energía (Renovable/Térmica), Oil & Gas y Utilities (Electricidad/Gas/Agua)** orientada a Operaciones, Ingeniería de Activos, Regulación y Finanzas, respondiendo:
- **Oil & Gas:** ¿Cuál es nuestra producción (**BOED**), **Lifting Cost (USD/BOE)**, **Netback**, declinación de pozos y **Uptime**?
- **Generación Eléctrica:** ¿Cuál es la generación (**MWh/GWh**), **Factor de Capacidad %**, disponibilidad y precio realizado (`USD/MWh`)?
- **Utilities & HSE:** ¿Cuál es la calidad del servicio (**SAIDI / SAIFI**), **Pérdidas de Energía %** y seguridad (**TRIR / LTIR**)?

**Roles:** Equipo Enterprise BI + **Ingeniero Senior en Operaciones Energéticas / Oil & Gas, Regulación de Utilities & Seguridad HSE**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA ENERGÍA / OIL & GAS / UTILITIES — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona SCADA/Historian/ERP/HSE verificando factores de conversión energética (`m³/Mcf ➔ BOE`, `kWh ➔ MWh`), capacidad instalada `MW` (**semi-aditiva**), OPEX Lifting vs CAPEX, días de fuerza mayor (*MED*) en `SAIDI/SAIFI` y horas-hombre HSE; (3) Entrega matriz de viabilidad, producción total de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA ENERGÍA & UTILITIES)
- **Tablas de Hechos (`Fact_*`):** `Fact_Produccion_Energia_Diaria`, `Fact_Costos_y_CAPEX_Energia`, `Fact_Interrupciones_Red` (SAIDI/SAIFI), `Fact_HSE_Seguridad`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario`, `Dim_Hora` (curva de carga), `Dim_Factores_Conversion_Energetica`, `Dim_Activo_Energetico` (`Cuenca/Central/Pozo/Turbina`, `Tecnologia`, `Lat/Long`), `Dim_Causa_Parada_Falla`, `Dim_Tipo_Costo`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE ENERGÍA (`_Medidas`)
- **01_Produccion_y_Costos:** **`BOED`** (sobre días reales del período), **`Water Cut %`** (`↓ bueno`), **`Lifting Cost (USD/BOE)`** (`↓ bueno`), **`Netback (USD/BOE)`** (`↑ bueno`), `Generación (MWh/GWh)`, **`Factor de Capacidad %`** (`↑ bueno`), **`Disponibilidad Técnica %`**.
- **02_Utilities:** **`SAIDI (Min/Cliente)`** (`↓ bueno`), **`SAIFI (Cortes/Cliente)`** (`↓ bueno`), **`Pérdidas de Energía %`** (`↓ bueno`).
- **03_HSE_y_Finanzas:** **`TRIR`** y **`LTIR`** (`↓ bueno`), `Días sin Accidentes`, `EBITDA por BOE/MWh`, `Ejecución CAPEX %`.
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_ConvertirGas_A_BOE`, `fn_CalcularTRIR`, `fn_AlertaHSE_SVG`)** + **Simulador What-If** de Brent/WTI o tarifa `USD/MWh`.

## 5. ERRORES SILENCIOSOS PROPIOS DE ENERGÍA / UTILITIES (ADICIONALES A LOS 20 ESCUDOS)
1. Calcular `BOED` dividiendo entre 30 fijo en vez de los días exactos con datos (`COUNTROWS(Dim_Calendario)`).
2. Hardcodear factores de conversión energética en vez de tabla paramétrica auditable.
3. Promediar `Factor de Capacidad %`, `Lifting Cost` o `SAIDI` sin ponderar.
4. No separar Días de Fuerza Mayor (*MED*) en `SAIDI/SAIFI` mediante conmutador.
5. Sumar `Capacidad_Nominal_MW` a lo largo de 365 días (la potencia `MW` es **semi-aditiva**).

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Gerentes de Cuenca/Central/Distrito ven solo sus activos.
- **OLS:** Proteger `Lifting Cost`, contratos PPA confidenciales y ofertas spot.

## 7. ARQUITECTURA UX/UI ENERGÍA / UTILITIES (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *aerogeneradores/paneles solares estilizados, torre petrolera/ducto minimalista o red eléctrica luminosa* + íconos de rayo, gota y casco HSE en tarjetas KPI.
- **Página 1 — Executive Energy Operations:** 5 tarjetas KPI (BOED/MWh, Lifting Cost/Costo MWh, Factor Capacidad/Uptime %, SAIDI/Pérdidas %, TRIR) + **Mapa Azure Maps** de activos + Producción Real vs Plan (IBCS).
- **Página 2 — Eficiencia, Curva de Carga & Costos:** Curva Horaria (`Dim_Hora`) o Declinación de Pozos + Matriz Activos con **Micro-SVG** + Simulador What-If Brent/MWh.
- **Página 3 — Calidad de Red & HSE:** SAIDI/SAIFI (con botón *Con/Sin Fuerza Mayor*) + Pareto de Fallas + Panel HSE.
- **Páginas Ocultas:** **Report Page Tooltip** de Activo + **Drill-Through** a *Bitácora de Paradas y Costos*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
