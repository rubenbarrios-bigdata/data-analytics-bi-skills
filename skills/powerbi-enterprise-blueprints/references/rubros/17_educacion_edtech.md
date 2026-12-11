# PROYECTO POWER BI ENTERPRISE (2026): EDUCACIÓN & EDTECH (MATRÍCULA, RETENCIÓN & DESEMPEÑO)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una solución de **Educational Intelligence & Student Success** para Universidades, Institutos, Colegios y Plataformas EdTech, respondiendo:
- ¿Cómo evolucionan el embudo de admisiones, la **matrícula de estudiantes únicos**, becas y morosidad?
- ¿Cuál es la **Retención / Deserción por Cohorte** y qué estudiantes muestran **alerta temprana de abandono**?
- ¿Cuál es el **Completion Rate %**, aprobación y **NPS Académico**?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Learning Analytics (LMS), Retención Estudiantil & Gestión Universitaria/EdTech**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA EDUCACIÓN / EDTECH — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona SIS/LMS/CRM Admisiones verificando **calendario académico** (cuatrimestres/semestres), separación de `Estudiantes Únicos` vs `Inscripciones a Materias`, exclusión de graduados al calcular deserción y privacidad estudiantil (FERPA/menores); (3) Entrega matriz de viabilidad, matrícula exacta y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA EDUCACIÓN & EDTECH)
- **Tablas de Hechos (`Fact_*`):** `Fact_Matriculas_y_Rendimiento`, `Fact_Embudo_Admisiones`, `Fact_Aranceles_y_Becas`, `Fact_Encuestas_NPS_Docente`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (**Calendar-Based TI** para Ciclos Lectivos y Cohortes), `Dim_Programa_Curso`, `Dim_Estudiante_Anonimizado` (sin PII sensible), `Dim_Docente_Tutor`, `Dim_Sede_Campus`, `Dim_Canal_Captacion`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE EDUCACIÓN (`_Medidas`)
- **01_Matricula:** **`Estudiantes Únicos Activos`** (`DISTINCTCOUNT`), `Total Inscripciones`, **`Conversión Admisiones %`**, **`CAC Educativo`** (`↓ bueno`), **`% Ocupación Cupos`**.
- **02_Retencion_y_Exito:** **`Retención de Cohorte %`** (excluyendo graduados — `↑ bueno`), **`Deserción (Dropout %)`** (`↓ bueno`), **`Completion Rate %`** (`↑ bueno`), **`Tasa Aprobación %`**, **`Estudiantes en Riesgo Temprano`** (`↓ bueno`).
- **03_Calidad_y_Finanzas:** **`NPS Académico`** (`% Promotores - % Detractores`), `Promedio Calificaciones`, `Ingreso Neto Aranceles`, `Tasa Beca %`, **`Morosidad %`** (`↓ bueno`).
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_CalcularNPS` y `fn_AlertaDesercion_SVG`)** + **Matriz Retención por Cohorte** + **Simulador What-If** de retención.

## 5. ERRORES SILENCIOSOS PROPIOS DE EDUCACIÓN / EDTECH (ADICIONALES A LOS 20 ESCUDOS)
1. Confundir `Inscripciones a Materias (COUNTROWS)` con **`Estudiantes Únicos (DISTINCTCOUNT)`**.
2. Contar **Graduados** como "Desertores" al período siguiente.
3. Calcular `NPS` con promedio simple de notas 0–10 en vez de `% Promotores - % Detractores`.
4. Sumar matrícula activa entre cuatrimestres (usar `DISTINCTCOUNT` en totales anuales).
5. Exponer identidad de menores o romper anonimato en encuestas docentes (`N >= 5`).

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Decanos/Directores ven su Facultad/Carrera; Tutores ven sus comisiones.
- **OLS / Privacidad:** Ocultar morosidad/becas a docentes; anonimizar encuestas NPS.

## 7. ARQUITECTURA UX/UI EDUCACIÓN / EDTECH (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *birrete/diploma moderno estilizado, laptop e-learning con libros geométricos o campus universitario minimalista* + íconos de graduación, libro y usuarios en tarjetas KPI.
- **Página 1 — Executive Academic Overview:** 5 tarjetas KPI (Estudiantes Únicos, Retención %, Completion %, NPS Académico, Recaudación/Morosidad %) + Evolución Matrícula (Nuevos vs Reinscriptos) + Ranking Programas.
- **Página 2 — Cohortes & Alerta Temprana:** Mapa de Calor de Retención + **Decomposition Tree** de Deserción + Matriz de Alerta Temprana con **Micro-SVG**.
- **Página 3 — Admisiones, Calidad (NPS) & Finanzas:** Embudo Admisiones + Scatter (`Completion %` vs `NPS`) + Aranceles/Becas/Mora + Simulador What-If.
- **Páginas Ocultas:** **Report Page Tooltip** de Programa + **Drill-Through** a *Comisión / Estudiantes en Riesgo*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
