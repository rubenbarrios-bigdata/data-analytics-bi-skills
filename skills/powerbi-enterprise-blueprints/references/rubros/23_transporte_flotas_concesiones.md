# PROYECTO POWER BI ENTERPRISE (2026): TRANSPORTE, MOVILIDAD, FLOTAS & CONCESIONES VIALES

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una solución para **Concesiones Viales / Autopistas (Peajes y Tránsito), Transporte y Flotas**, respondiendo:
- **Concesiones Viales:** ¿Cómo evolucionan el **TMDA**, la recaudación por corredor/estación/franja horaria, la penetración **TelePASE / Free-Flow** y la evasión?
- **Flotas & Transporte:** ¿Cuál es el **Costo/Km**, rendimiento de combustible (`Km/L`), **Disponibilidad Mecánica %**, **OTP %** y `% Km Vacíos`?
- **Seguridad Vial:** ¿Dónde se concentran los siniestros y cuál es el tiempo de asistencia vial?

**Roles:** Equipo Enterprise BI + **Ingeniero Senior en Movilidad, Ingeniería de Tránsito / Concesiones Viales (ITS/Peajes) & Telemetría de Flotas**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA TRANSPORTE / CONCESIONES — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona Peajes/Free-Flow/GPS/Combustible/Siniestros verificando pre-agregación horaria en SQL/Fabric, cambios históricos de **cuadros tarifarios (SCD Tipo 2)**, clasificación Día Hábil vs Fin de Semana/Feriado y coordenadas GIS; (3) Entrega matriz de viabilidad, tránsito y recaudación de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA MOVILIDAD & CONCESIONES)
- **Tablas de Hechos (`Fact_*`):** `Fact_Transito_Peajes_Horario` (Fecha × Hora × Estación × Sentido × Categoría × MedioPago), `Fact_Operacion_Flota_Viajes`, `Fact_Seguridad_Vial_Incidentes`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (`Tipo_Dia`: Hábil/Fin de Semana/Feriado), **`Dim_Hora` (`Franja_Tarifaria`: Pico/Valle/Nocturno)**, `Dim_Corredor_Estacion` (`Lat/Long`), `Dim_Categoria_Vehicular`, `Dim_Medio_Pago`, `Dim_Unidad_Flota`, `Dim_Tarifa_Vigente` (**SCD Tipo 2**).

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO (`_Medidas`)
- **01_Transito_y_Peajes:** `Tránsito Total`, **`TMDA (Tránsito Medio Diario)`**, `Recaudación Total ($)`, **`Tarifa Media (sobre Pasadas Pagas)`**, **`% Telepeaje / Free-Flow`** (`↑ bueno`), **`Tasa Evasión %`** (`↓ bueno`), `Tiempo Paso Estación (Seg)`.
- **02_Flotas:** `Km Totales`, **`% Km Vacíos`** (`↓ bueno`), **`Costo/Km ($/Km)`** (`↓ bueno`), **`Km/L`** (`↑ bueno`), **`OTP %`** (`↑ bueno`), **`Disponibilidad Flota %`**, `Factor Ocupación %`.
- **03_Seguridad_Vial:** **`Índice Siniestralidad`** (por 100M veh-km — `↓ bueno`), **`Tiempo Arribo Asistencia (Min)`** (`↓ bueno`).
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_TMDA_PorTipoDia` y `fn_EstadoVia_SVG`)** + **Simulador What-If** de Tarifa/Elasticidad y Combustible.

## 5. ERRORES SILENCIOSOS PROPIOS DE TRANSPORTE / CONCESIONES (ADICIONALES A LOS 20 ESCUDOS)
1. Comparar tránsito mensual YoY sin separar Día Hábil vs Fin de Semana/Feriados.
2. Promediar `Km/L` o `$/Km` por viaje sin ponderar por kilómetros totales.
3. Incluir vehículos exentos en el denominador de `Tarifa Media`.
4. Cargar pasadas crudas sin pre-agregar a grano horario (colapsa VertiPaq).
5. Ignorar anomalías de odómetro o cargas sin distancia.

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Jefes de Corredor/Base ven su ámbito; Ente Regulador ve solo KPIs regulatorios.
- **OLS:** Proteger márgenes netos de concesión y costos internos de nómina/contratos.

## 7. ARQUITECTURA UX/UI TRANSPORTE / CONCESIONES (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *autopista moderna con pórtico free-flow luminoso, flota/camión con ruta GPS o mapa de movilidad inteligente* + íconos de ruta, vehículo y combustible en tarjetas KPI.
- **Página 1 — Executive Mobility / Concession Overview:** 5 tarjetas KPI (TMDA/Km, Recaudación/Costo Km, % Telepeaje/OTP %, Evasión/Km Vacíos %, Tiempo Asistencia) + **Mapa Azure Maps** de corredores/estaciones + Evolución TMDA y Recaudación.
- **Página 2 — Perfil Horario (`Dim_Hora`) & Estaciones/Flota:** **Curva Horaria 00h–23h** (Día Hábil vs Fin de Semana) + Matriz Estaciones/Unidades con **Micro-SVG**.
- **Página 3 — Seguridad Vial, Mantenimiento & Simulador:** Heatmap Siniestralidad por Tramo/Hora + Eficiencia Combustible/Mantenimiento + Simulador What-If.
- **Páginas Ocultas:** **Report Page Tooltip** de Estación/Unidad + **Drill-Through** a *Detalle por Categoría / Bitácora Siniestros*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
