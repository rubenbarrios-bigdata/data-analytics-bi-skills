# PROYECTO POWER BI ENTERPRISE (2026): MANUFACTURA, PRODUCCIÓN & OPERACIONES INDUSTRIALES

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una solución de **Excelencia Operacional e Industria 4.0** para Dirección de Planta, Producción, Mantenimiento y Calidad, respondiendo:
- ¿Cuál es nuestra eficiencia real (**OEE = Disponibilidad × Rendimiento × Calidad**) por planta, línea, máquina y turno?
- ¿Cuáles son las mayores paradas no planificadas (**Pareto TPM**) y confiabilidad (**MTBF / MTTR**)?
- ¿Dónde se concentran el **Scrap**, **FPY** y los desvíos de costo unitario?

**Roles:** Equipo Enterprise BI + **Ingeniero Industrial Senior especialista en Lean Manufacturing, OEE (TPM), MES/SCADA & Mantenimiento**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA MANUFACTURA — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona MES/ERP/SCADA/CMMS verificando **Turno Noche asignado a `Fecha_Produccion` única**, paradas planificadas vs no planificadas, `Tiempo_Ciclo_Ideal` por máquina/SKU, unidades buenas/retrabajo/scrap y unidades físicas; (3) Entrega matriz de viabilidad, totales de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA MANUFACTURA)
- **Tablas de Hechos (`Fact_*`):** `Fact_Produccion_Turno`, `Fact_Paradas_Downtime` (1 evento con inicio/fin), `Fact_Mantenimiento_CMMS`, `Fact_Calidad_Inspeccion`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (`Fecha_Produccion`), `Dim_Hora`, `Dim_Planta_Linea` (`Planta ➔ Área ➔ Línea ➔ Máquina`), `Dim_Turno`, `Dim_Producto_SKU` (`Tiempo_Ciclo_Estandar`), `Dim_Causa_Parada`, `Dim_Tipo_Defecto`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE MANUFACTURA (`_Medidas`)
- **01_OEE (Ponderado Obligatorio):** **`Disponibilidad %`**, **`Rendimiento %`**, **`Calidad %`**, **`OEE %`** (`Disp * Rend * Cal`, clase mundial >= 85% — `↑ bueno`), **`TEEP %`**.
- **02_Mantenimiento:** **`Downtime No Planificado (Hrs)`** (`↓ bueno`), **`% Mantenimiento Preventivo`**, **`MTBF (Hrs)`** (`↑ bueno`), **`MTTR (Hrs)`** (`↓ bueno`).
- **03_Calidad_y_Costos:** **`Tasa Scrap %`** (`↓ bueno`), **`FPY %`** (`↑ bueno`), **`COPQ ($)`** (`↓ bueno`), **`Desvío Costo Real vs Estándar`**, **`Schedule Attainment %`**.
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_FormatearMinutos_HHMM` y `fn_BarraOEE_SVG`)** + **Simulador What-If** de impacto de +3 pp en OEE.

## 5. ERRORES SILENCIOSOS PROPIOS DE MANUFACTURA (ADICIONALES A LOS 20 ESCUDOS)
1. Promediar `OEE %` de líneas/turnos (`AVERAGE`) en vez de multiplicar los 3 factores calculados sobre tiempos/unidades totales agregadas.
2. Partir el Turno Noche en dos fechas calendario distintas.
3. Mezclar Paradas Planificadas dentro de Disponibilidad de OEE (eso es TEEP).
4. `Rendimiento % > 100%` por `Tiempo_Ciclo_Ideal` desactualizado (disparar alerta de ingeniería).
5. Sumar distintas unidades físicas sin tabla de factores de conversión.

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Gerentes de Planta ven su `Planta`; Supervisores ven sus líneas/turnos.
- **OLS:** Restringir costos unitarios y márgenes estándar a perfiles de planta operativos.

## 7. ARQUITECTURA UX/UI MANUFACTURA (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *brazo robótico/línea de producción Industria 4.0, silueta de planta industrial con engranajes limpios o tablero técnico de control* + íconos de engranaje, cronómetro y calidad en tarjetas KPI.
- **Página 1 — Planta & OEE Executive View:** 5 tarjetas KPI (OEE %, Disponibilidad %, Rendimiento %, Calidad %, Downtime Hrs) + Cascada **Pérdidas de Tiempo OEE** + Matriz Plantas/Líneas con **Micro-SVG**.
- **Página 2 — Pareto de Paradas & Confiabilidad:** Pareto 80/20 de Causas de Parada + Heatmap `Turno × Dim_Hora` + Scatter `MTBF vs MTTR`.
- **Página 3 — Calidad, Scrap & Costos:** Evolución Scrap % y FPY % + COPQ + Real vs Estándar + Simulador What-If OEE.
- **Páginas Ocultas:** **Report Page Tooltip** de Máquina/Línea + **Drill-Through** a *Bitácora de Paradas y Órdenes*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
