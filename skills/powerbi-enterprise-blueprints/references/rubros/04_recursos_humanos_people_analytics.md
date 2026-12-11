# PROYECTO POWER BI ENTERPRISE (2026): RECURSOS HUMANOS & PEOPLE ANALYTICS

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma ejecutiva de **People Analytics** orientada a CHRO, Gerentes de Talento, HRBPs y Dirección General, respondiendo:
- ¿Cuál es nuestra dotación activa (**Headcount / FTE**) y qué áreas sufren mayor **rotación voluntaria**?
- ¿Qué tan eficiente es la selección (**Time-to-Hire**, **Time-to-Fill**, **Costo por Contratación**, **Rotación Temprana < 90d**)?
- ¿Cuál es el impacto de la masa salarial, **absentismo**, horas extras y **equidad salarial**?

**Roles:** Equipo Enterprise BI + **Especialista Senior en People Analytics, Compensaciones & Privacidad de Datos Laborales (PII/RLS/OLS)**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA RRHH — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona HRIS/Nómina/ATS/Asistencia verificando fechas alta/baja, bajas voluntarias vs involuntarias, cambios históricos (**SCD Tipo 2**), definición de `FTE` y anonimización PII; (3) Entrega matriz de viabilidad, dotación y nómina de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA RRHH)
- **Tablas de Hechos (`Fact_*`):** `Fact_Dotacion_Snapshot` (**Semi-Aditiva** o patrón *Events in Progress*), `Fact_Movimientos_Personal` (Altas, Bajas Voluntarias/Involuntarias, Promociones), `Fact_Reclutamiento_ATS`, `Fact_Asistencia_Absentismo`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario`, `Dim_Empleado` (**SCD Tipo 2**, anonimizado: `Rango_Etario`, `Genero`, `Banda_Salarial`, `Modalidad`), `Dim_Organizacion` (`Empresa ➔ Dirección ➔ Gerencia ➔ Departamento`), `Dim_Puesto`, `Dim_Ubicacion`, `Dim_Motivo_Baja`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE RRHH (`_Medidas`)
- **01_Dotacion (Semi-Aditivo):** **`Headcount Activo`**, **`Headcount Promedio`**, **`FTE Total`**, **`Antigüedad Promedio`**, **`Span of Control`**.
- **02_Rotacion (`↓ bueno`):** `Altas`, `Bajas Voluntarias/Involuntarias`, **`Rotación Total %`**, **`Rotación Voluntaria Anualizada %`**, **`Rotación Temprana (<90d) %`**, **`Retención Talento Clave %`**.
- **03_Reclutamiento_y_Asistencia:** **`Time-to-Fill`**, **`Time-to-Hire`**, **`Costo por Contratación`**, **`Tasa Absentismo %`** (`↓ bueno`), **`% Horas Extra`**.
- **04_Compensaciones:** `Masa Salarial Total`, `Costo Laboral/FTE`, **`Compa-Ratio`**, **`Brecha Salarial Ajustada %`** (protegidas con **DAX UDF `fn_PrivacidadMinimoN`** ocultando grupos `< 5 empleados`).

## 5. ERRORES SILENCIOSOS PROPIOS DE RRHH (ADICIONALES A LOS 20 ESCUDOS)
1. Sumar `Headcount` a través de los meses (siempre **semi-aditivo** / *Events in Progress*).
2. Usar `Headcount Final` en vez de `Headcount Promedio` en denominadores de rotación.
3. Romper confidencialidad en filtros combinados sin umbral **`k-anonymity < 5 personas`**.
4. Omitir **SCD Tipo 2** en transferencias internas de departamento.
5. Contar recontrataciones (*re-hires*) sin separar `ID_Contrato / Episodio`.

## 6. SEGURIDAD (RLS / OLS — CRÍTICO EN RRHH)
- **RLS Jerárquico Dinámico (`PATH()` / `PATHCONTAINS()` + `USERPRINCIPALNAME()`):** Cada líder ve solo su rama organizacional.
- **OLS Estricto:** Ocultar salarios y `Compa-Ratio` a perfiles no autorizados; anonimizar PII.

## 7. ARQUITECTURA UX/UI RRHH (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *tarjetas de perfiles de colaboradores (como el estilo moderno Azul Océano/Turquesa), equipo diverso estilizado o silueta de crecimiento profesional* + íconos de personas, reloj y currículum en tarjetas KPI.
- **Página 1 — Executive People Overview:** 5 tarjetas KPI (Headcount, Rotación Voluntaria %, Masa Salarial, Absentismo %, Time-to-Hire) + Cascada de Dotación (`HC Inicial ➔ Altas ➔ Bajas ➔ HC Final`) + Evolución 12M Rotación vs Meta.
- **Página 2 — Retención & Causa Raíz:** **Decomposition Tree** de Bajas Voluntarias + Matriz por Departamento con **Micro-SVG** (barra de rotación, pill de alerta y sparkline).
- **Página 3 — Reclutamiento (ATS), Absentismo & Compensaciones:** Embudo ATS + Ranking de fuentes + Dispersión `Compa-Ratio` por Banda (con protección `< 5 personas`).
- **Páginas Ocultas:** **Report Page Tooltip** de Departamento + **Drill-Through** a *Detalle de Gerencia / Vacantes*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** con validación de semi-aditividad, RLS/OLS + `k-anonymity < 5` y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
