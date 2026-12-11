# PROYECTO POWER BI ENTERPRISE (2026): CINE, MEDIOS, ENTRETENIMIENTO & STREAMING (BOX OFFICE & OTT)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma de **Cinema Exhibition (Box Office), Distribución y Streaming (OTT)** para Cadenas de Cine, Distribuidoras y Plataformas Digitales, respondiendo:
- **Cine:** ¿Cuál es el **Box Office**, **Admissions**, **PSA (Ingreso/Pantalla)**, **Ocupación por función** y **Per Cap (Confitería/Espectador)**?
- **Estrenos:** ¿Cómo es la caída **WoW Drop % (Semana 2 vs 1)** y el **ROI** tras *Film Rental* y P&A?
- **Streaming OTT:** ¿Cuál es el **Watch Time**, **Completion Rate %**, **Costo por Hora Vista (CPH)** y **eCPM / Ad Fill Rate %**?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Cinema Exhibition (Box Office/Concessions), Streaming OTT & Media Monetization**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA CINE / STREAMING — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona POS Cine/Taquilla/Concesiones o Telemetría OTT verificando **Semana Cinematográfica (Jueves a Miércoles)**, % variable de *Film Rental*, separación Taquilla vs Confitería y `Viewers` únicos no sumables; (3) Entrega matriz de viabilidad, taquilla/watch time de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA CINE & STREAMING)
- **Tablas de Hechos (`Fact_*`):** `Fact_Taquilla_Funciones` (1 función con `Semana_En_Cartelera`, `Film_Rental`), `Fact_Confiteria_Concessions`, `Fact_Streaming_Consumo_OTT`, `Fact_Inversion_Titulos`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (**Calendar-Based TI** para **Semana Cine Jue–Mié**), `Dim_Hora` (Matinée/Tarde/Prime/Trasnoche), `Dim_Titulo_Contenido`, `Dim_Complejo_Sala`, `Dim_Dispositivo_Plataforma`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO (`_Medidas`)
- **01_BoxOffice:** `Taquilla Neta`, `Admissions`, **`ATP`**, **`Ocupación Salas %`** (`↑ bueno`), **`PSA (Per Screen Average)`**, **`WoW Hold/Drop %`**, **`Film Rental %`** (`↓ bueno`), **`Margen Neto Exhibición $`**.
- **02_Confiteria:** `Venta Confitería`, **`Per Cap (Venta Candy / Espectadores Totales)`** (`↑ bueno`), **`Strike Rate %`**, `Margen Confitería %`.
- **03_Streaming_OTT:** **`Watch Time (Horas)`**, **`Completion Rate %`** (`↑ bueno`), **`CPH (Costo/Hora Vista)`** (`↓ bueno`), **`ROI Título`**, **`eCPM`** (`↑ bueno`), **`Ad Fill Rate %`**.
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_PerCap_Cine`, `fn_HoldDrop_WoW`, `fn_OcupacionSala_SVG`)** + **Curvas de Decaimiento alineadas por `Semana 1 a 8` desde Estreno**.

## 5. ERRORES SILENCIOSOS PROPIOS DE CINE / STREAMING (ADICIONALES A LOS 20 ESCUDOS)
1. Usar semanas Lunes–Domingo partiendo el *Opening Weekend* (usar **Semana Cine Jue–Mié**).
2. Calcular `Per Cap` dividiendo sobre transacciones de candy en vez de **Espectadores Totales de Taquilla**.
3. Sumar `Usuarios_Unicos_Viewers` diarios en OTT (no aditivos; usar `Watch Time` o `DISTINCTCOUNT`).
4. Omitir `Film Rental %` al comparar rentabilidad de Taquilla vs Confitería.
5. Comparar estrenos en fecha calendario en vez de eje relativo `Semana_En_Cartelera (1..8)`.

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Gerentes ven sus complejos; Distribuidoras/Estudios ven solo sus títulos licenciados.
- **OLS:** Proteger acuerdos `% Film Rental`, costos de licencias y márgenes de confitería.

## 7. ARQUITECTURA UX/UI CINE & STREAMING (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *cámara filmadora de cine estilizada, claqueta + rollo de película moderno o pantalla streaming luminosa* + íconos de cámara, ticket, palomitas y play en tarjetas KPI.
- **Página 1 — Executive Box Office / OTT Overview:** 5 tarjetas KPI (Box Office/Watch Time, Espectadores/Viewers, Ocupación/Completion %, Per Cap/eCPM, Margen Neto) + Top Títulos con **Micro-SVG** + Evolución Semanal.
- **Página 2 — Curvas de Estreno & Horarios:** **Curvas Comparativas alineadas por `Semana 1–8`** + Heatmap `Día × Dim_Hora` + Formatos (IMAX/3D/2D).
- **Página 3 — Confitería / Monetización Ads & ROI:** Scatter (`Costo Título` vs `Margen/Watch Time`) + `Per Cap` y `Strike Rate %` por Complejo (o `eCPM`/`Fill Rate`).
- **Páginas Ocultas:** **Report Page Tooltip** de Título/Complejo + **Drill-Through** a *Ficha Completa de Título*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
