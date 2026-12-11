# PROYECTO POWER BI ENTERPRISE (2026): LEGAL, COMPLIANCE, AUDITORÍA INTERNA & RIESGOS (GRC)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una solución de **Legal Operations, Compliance y GRC** para General Counsel, Compliance, Comité de Auditoría y Riesgos, respondiendo:
- **Litigios:** ¿Cuántos expedientes activos tenemos, cuál es el **Monto Reclamado** vs **Provisión NIC 37 (Probable/Posible/Remota)** y el **Legal Spend**?
- **Contratos (CLM):** ¿Qué contratos vencen (considerando **Fecha Límite de Preaviso**) y cuánto demora la revisión legal?
- **Riesgos & Auditoría:** ¿Cómo luce nuestra **Matriz de Calor `5×5` (Inherente vs Residual)** y qué hallazgos críticos están vencidos?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Legal Operations, ERM (COSO/ISO 31000), Auditoría Interna & NIC 37**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA LEGAL & GRC — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona sistemas Legal/CLM/GRC verificando probabilidad NIC 37 (`Probable/Posible/Remota`), escala `5×5` Inherente/Residual, `Dias_Preaviso_Cancelacion` de contratos y confidencialidad extrema (Privilegio Abogado-Cliente / Canal de Denuncias); (3) Entrega matriz de viabilidad, contingencia/provisión de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA LEGAL & GRC)
- **Tablas de Hechos (`Fact_*`):** `Fact_Litigios_Contingencias` (**Semi-Aditiva** en saldos), `Fact_Contratos_CLM`, `Fact_Riesgos_ERM` (**Semi-Aditiva**), `Fact_Auditoria_Hallazgos`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario`, `Dim_Fuero_Materia_Legal`, `Dim_Estudio_Juridico_Externo`, `Dim_Proceso_Area_Responsable`, `Dim_Categoria_Riesgo`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO (`_Medidas`)
- **01_Litigios (Semi-Aditivo):** **`Expedientes Activos`** (*Events in Progress*), **`Contingencia Reclamada ($)`** (`LASTNONBLANK`), **`Provisión NIC 37 ($)`** (`Probable`), **`Tasa Éxito/Acuerdo %`**, **`% Ahorro sobre Reclamado`**, **`Legal Spend ($)`** (`↓ bueno`).
- **02_Contratos_CLM:** **`Contratos por Vencer por Fecha Preaviso (30/60/90d)`**, `Valor en Riesgo Renovación Auto ($)`, **`Ciclo Revisión Legal (Días)`** (`↓ bueno`).
- **03_Riesgos_y_Auditoria:** **`Riesgos Críticos Residuales (>=15)`** (`↓ bueno`), **`% Reducción Riesgo por Controles`** (`↑ bueno`), **`Hallazgos Abiertos`**, **`% Hallazgos Vencidos`** (`↓ bueno`), **`% Plan Auditoría`**.
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_ColorZonaRiesgo_5x5` y `fn_BadgeCriticidad_SVG`)** + **Field Parameter** (Matriz `5×5` Inherente vs Residual).

## 5. ERRORES SILENCIOSOS PROPIOS DE LEGAL & GRC (ADICIONALES A LOS 20 ESCUDOS)
1. Sumar `Monto_Reclamado` de juicios activos entre cortes mensuales (estrictamente **semi-aditivo**).
2. Mezclar contingencias `Posibles/Remotas` dentro de la **Provisión Contable NIC 37** (`Probable`).
3. Alertar contratos solo por `Fecha_Vencimiento` ignorando **`Fecha_Limite_Preaviso`**.
4. Ocultar hallazgos de auditoría vencidos mediante reprogramaciones sucesivas (exponer `Cantidad_Reprogramaciones`).
5. Fuga de identidad de denunciantes o partes en reportes generales.

## 6. SEGURIDAD (RLS / OLS — ALTAMENTE CONFIDENCIAL)
- **RLS Dinámico:** Risk/Audit Owners ven solo su área; Comité de Auditoría/General Counsel ven visión global.
- **OLS / Privilegio Legal:** Restringir estrategias judiciales y Canal de Denuncias exclusivamente a Legal/Compliance.

## 7. ARQUITECTURA UX/UI LEGAL & GRC (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *balanza de justicia moderna minimalista, escudo de cumplimiento/auditoría o documento contractual con sello digital* + íconos de balanza, contrato y escudo en tarjetas KPI.
- **Página 1 — Executive GRC & Legal Overview:** 5 tarjetas KPI (Contingencia $, Provisión NIC 37 $, Legal Spend $, Riesgos Críticos, % Hallazgos Vencidos) + **Matriz de Calor `5×5`** (selector Inherente vs Residual) + Evolución Provisión y Legal Spend.
- **Página 2 — Litigios, Estudios Externos & Contratos (CLM):** Contingencias por Fuero/Probabilidad + Ranking Estudios Externos + **Semáforo Contratos por Fecha Límite de Preaviso**.
- **Página 3 — Auditoría Interna & Compliance:** Matriz de Áreas con **Micro-SVG** (Hallazgos, % Vencidos, Reprogramaciones) + Avance Capacitación Compliance.
- **Páginas Ocultas:** **Report Page Tooltip** de Área/Riesgo + **Drill-Through** a *Expediente / Plan de Acción*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
