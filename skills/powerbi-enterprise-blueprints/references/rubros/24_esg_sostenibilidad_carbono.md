# PROYECTO POWER BI ENTERPRISE (2026): ESG, SOSTENIBILIDAD & HUELLA DE CARBONO (CSRD / GRI / NET-ZERO)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma auditable de **Sostenibilidad y Reporte ESG (GHG Protocol, GRI, ISSB, CSRD)** para Sostenibilidad, CFO y Comité de Auditoría, respondiendo:
- **Environmental (E):** ¿Cuántas **$tCO_2e$** emitimos en **Scope 1, 2 (Location vs Market) y 3** frente a la trayectoria **Net-Zero / SBTi**? ¿Cuál es nuestro `% Energía Renovable`, huella hídrica y `% Reciclaje`?
- **Social (S) & Governance (G):** Diversidad en liderazgo, brecha salarial, capacitación, seguridad y auditoría ESG de proveedores.

**Roles:** Equipo Enterprise BI + **Consultor Senior en Sostenibilidad, GHG Protocol (Scope 1–2–3), CSRD/GRI & Auditoría de Factores de Emisión**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA ESG — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona consumos energéticos, Scope 3, agua/residuos y **Tablas de Factores de Emisión** (DEFRA/EPA/IEA) verificando versionado por año (**SCD Tipo 2**), separación **Scope 2 Location vs Market**, estandarización a `tCO2e` y definición del **Año Base (Baseline)**; (3) Entrega matriz de viabilidad, huella total exacta y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA ESG)
- **Tablas de Hechos (`Fact_*`):** `Fact_Actividad_Emisiones_GHG` (`Emisiones_tCO2e_Location`, `Emisiones_tCO2e_Market`, `Calidad_Dato_Tier`), `Fact_Energia_Agua_Residuos`, `Fact_Metas_NetZero_Trayectoria`, `Fact_Indicadores_Social_Gobernanza`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (`Es_Anio_Base_Baseline`), `Dim_Factor_Emision` (**SCD Tipo 2** por Año y País), `Dim_Alcance_GHG` (Scope 1, 2, Scope 3 Cat 1–15), `Dim_Sede_Unidad` (`Zona_Estres_Hidrico`, `Lat/Long`), `Dim_Ingresos_Produccion_Denominador`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE ESG (`_Medidas`)
- **01_Huella_Carbono (`↓ bueno`):** `Scope 1`, `Scope 2 Location`, `Scope 2 Market`, `Scope 3`, **`Huella Total (tCO2e)`** (con **Field Parameter** Location vs Market), **`% Reducción vs Baseline`**, **`Brecha Net-Zero`**, **`Intensidad de Carbono`** (`tCO2e / Millón USD`), **`% Datos Medidos Primarios`** (`↑ bueno`).
- **02_Circularidad:** **`% Energía Renovable`** (`↑ bueno`), **`% Reciclaje Residuos`** (`↑ bueno`), **`% Agua Reciclada`** (`↑ bueno`).
- **03_Social_Gobernanza:** `% Mujeres Liderazgo`, `Horas Capacitación/FTE`, `% Proveedores Auditados ESG`, `% Ética/Compliance`.
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_IntensidadCarbono` y `fn_TrayectoriaNetZero_SVG`)** + **Simulador What-If de Descarbonización**.

## 5. ERRORES SILENCIOSOS PROPIOS DE ESG (ADICIONALES A LOS 20 ESCUDOS)
1. **Sumar Scope 2 Location-Based + Market-Based juntos** (duplica emisiones eléctricas — alternar siempre con Field Parameter).
2. Sobrescribir factores de emisión de años previos sin **SCD Tipo 2** (rompe auditoría CSRD).
3. Mezclar `kgCO2e` con `tCO2e` sin dividir por 1,000.
4. Ocultar el % de estimaciones por gasto vs datos primarios en Scope 3.
5. Restar créditos de carbono (*Offsets*) de las emisiones brutas sin mostrarlos separados (prohibido por SBTi).

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Plantas/Países ven sus consumos; Comité ESG y Auditoría Externa ven consolidado global.
- **OLS / Privacidad:** Regla `k-anonymity (< 5 personas)` en diversidad y brecha salarial.

## 7. ARQUITECTURA UX/UI ESG (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *hoja sostenible con globo/red limpia, energía renovable minimalista o sello Net-Zero geométrico* + íconos de hoja, gota, reciclaje y balanza ética en tarjetas KPI.
- **Página 1 — Executive ESG & Net-Zero Scorecard:** 5 tarjetas KPI (Huella Total `tCO2e`, % vs Baseline, Intensidad Carbono, % Renovable, % Reciclaje) + **Curva Trayectoria Net-Zero vs SBTi** + Scope 1–2–3 (con selector Location/Market).
- **Página 2 — Ambiental & Scope 3:** **Mapa Azure Maps** de Sedes (`tCO2e` y Estrés Hídrico) + Pareto Scope 3 + Matriz Sedes con **Micro-SVG** + Simulador What-If.
- **Página 3 — Social, Gobernanza & Trazabilidad Auditoría:** Pilares S y G + Tabla auditable de **Factores de Emisión** (Fuente/Año/Calidad).
- **Páginas Ocultas:** **Report Page Tooltip** de Sede/Categoría + **Drill-Through** a *Bitácora Auditable CSRD/GRI*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
