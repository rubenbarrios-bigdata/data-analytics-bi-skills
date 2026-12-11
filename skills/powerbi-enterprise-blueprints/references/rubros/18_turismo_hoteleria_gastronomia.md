# PROYECTO POWER BI ENTERPRISE (2026): TURISMO, HOTELERÍA & GASTRONOMÍA (HOSPITALITY)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma de **Revenue Management Hotelero (USALI), Turismo y Gestión Gastronómica** para Directores de Hotel, Revenue Managers y Gerentes de F&B, respondiendo:
- ¿Cuál es nuestra **Ocupación %**, **ADR**, **RevPAR**, **Net RevPAR** (tras comisiones OTA), **TRevPAR**, **GOPPAR** y reservas futuras (**On The Books / Pick-up**)?
- ¿Cómo rinden los canales Directo vs OTAs y cuál es la **Tasa de Cancelación / No-Show**?
- En Gastronomía: ¿Cuál es el **Food Cost %**, **Ticket Promedio**, **RevPASH** y **Ingeniería de Menú**?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Hotel Revenue Management (USALI), Distribución OTA & Ingeniería de Menú F&B**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA HOSPITALITY — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona PMS/Channel Manager/POS verificando **expansión de estadías multi-noche (1 fila por noche de estadía)**, separación `Fecha Estadía` vs `Fecha Reserva`, tratamiento USALI de habitaciones `OOO` y recetas/costos F&B; (3) Entrega matriz de viabilidad, noches e ingresos exactos y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA HOSPITALITY)
- **Tablas de Hechos (`Fact_*`):** `Fact_Estadias_Noche_Hotel` (1 habitación × 1 noche), `Fact_Capacidad_Hotel_Diaria` (`Totales`, `OOO`, `Disponibles`), `Fact_Ventas_Gastronomia_POS` (con `HoraKey`).
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (`Fecha_Estadia` activa + `Fecha_Reserva` vía `USERELATIONSHIP`), `Dim_Hora`, `Dim_Hotel_Local`, `Dim_Tipo_Habitacion`, `Dim_Canal_Distribucion`, `Dim_Segmento_Huesped`, `Dim_Menu_Producto`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE HOSPITALITY (`_Medidas`)
- **01_Revenue_Management (USALI):** **`Ocupación % (OCC)`**, **`ADR`**, **`RevPAR`** (`OCC * ADR`), **`Net RevPAR`** (tras comisión OTA), **`TRevPAR`**, **`GOPPAR`**, **`ALOS`**, **`Booking Window`**, **`Cancelación % / No-Show %`** (`↓ bueno`), **`OTB & Pick-up (7d/30d)`** vs STLY.
- **02_Gastronomia_FB:** **`Food Cost %`** (meta 25%–32% — `↓ bueno`), **`Beverage Cost %`** (`↓ bueno`), `Check Average`, `Rotación Mesas`, **`RevPASH`** (`↑ bueno`), `Margen por Plato`.
- **03_DAX_Avanzado_2026:** **DAX UDF (`fn_NetRevPAR` y `fn_CuadranteMenu_SVG`)** + **Simulador What-If** (tarifa ADR vs Ocupación y migración OTA➔Directo).

## 5. ERRORES SILENCIOSOS PROPIOS DE HOSPITALITY (ADICIONALES A LOS 20 ESCUDOS)
1. No expandir reservas multi-noche a nivel 1 fila por noche (rompe ocupación >100% en cambios de mes).
2. Incluir reservas canceladas dentro de `ADR` o `RevPAR`.
3. Confundir `Fecha Reserva` con `Fecha Estadía` (usar `USERELATIONSHIP` para Pick-up).
4. Inconsistencia de habitaciones `OOO` en el denominador de `RevPAR` (documentar regla USALI).
5. Promediar `ADR` o `Food Cost %` sin ponderar.

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Gerentes ven solo su hotel/local; Revenue Managers su clúster.
- **OLS:** Proteger `GOPPAR` y comisiones contractuales OTA.

## 7. ARQUITECTURA UX/UI HOSPITALITY (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *hotel/resort estilizado, maleta + avión minimalista o silueta elegante de copa y plato gastronómico* + íconos de cama, calendario y cubiertos en tarjetas KPI.
- **Página 1 — Executive Revenue Management:** 5 tarjetas KPI (OCC %, ADR, RevPAR, Net RevPAR, Cancelación %) + Combo OCC % vs ADR/RevPAR + **On The Books (OTB)** 90d vs STLY.
- **Página 2 — Distribución OTA & Booking Window:** Directo vs OTAs (**RevPAR Bruto vs Net RevPAR**) con **Micro-SVG** + Booking Window y Cancelaciones + Simulador What-If.
- **Página 3 — Gastronomía (F&B) & Ingeniería de Menú:** **Matriz Ingeniería de Menú** (Estrellas, Caballos de Batalla, Enigmas, Perros) + Heatmap `Dim_Hora` de **RevPASH** + Food Cost %.
- **Páginas Ocultas:** **Report Page Tooltip** de Hotel/Canal + **Drill-Through** a *Reservas OTB / Escandallo F&B*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
