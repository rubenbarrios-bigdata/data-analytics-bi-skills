# PROYECTO POWER BI ENTERPRISE (2026): MINERÍA & RECURSOS NATURALES (MINING OPERATIONS)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma de **Operaciones Mineras, Planta Concentradora, Costos (C1 / AISC) y Seguridad HSE**, respondiendo:
- **Mina & Flota (ASARCO):** ¿Cuál es el tonelaje movido (**TMS**), **Stripping Ratio**, **Disponibilidad Mecánica %** y **Utilización Efectiva %** de flota pesada?
- **Planta & Metalurgia:** ¿Cuál es el **Throughput (tpd/tph)**, **Ley de Cabeza Ponderada**, **Recuperación Metalúrgica %** y **Producción Fina** (`oz`, `lb`, `t LCE`)?
- **Costos & Seguridad:** ¿Cuál es nuestro **Cash Cost C1**, **AISC** frente al precio del commodity y nuestro desempeño **HSE (`TRIFR / LTIFR`)**?

**Roles:** Equipo Enterprise BI + **Ingeniero de Minas / Metalurgia Senior especialista en Fleet Dispatch, Costos Mineros (C1 / AISC) & Seguridad HSE (ICMM)**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA MINERÍA — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona Dispatch/MineStar/Laboratorio/PI System/ERP/HSE verificando conversión metalúrgica (`g/t ➔ oz troy`, `% Cu ➔ lb`), estandarización a **Toneladas Métricas Secas (TMS)**, turnos 12h asignados a `Fecha_Operativa` única, modelo **ASARCO** y estándar **C1 / AISC**; (3) Entrega matriz de viabilidad, TMS y fino de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA MINERÍA)
- **Tablas de Hechos (`Fact_*`):** `Fact_Mina_Extraccion_Turno`, `Fact_Planta_Metalurgia_Diaria`, `Fact_Costos_Mineros_C1_AISC`, `Fact_HSE_Mineria` (Propios + Contratistas).
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (`Fecha_Operativa`), `Dim_Hora`, `Dim_Factores_Metalurgicos`, `Dim_Faena_Tajo_Planta`, `Dim_Flota_Equipo`, `Dim_Turno`, `Dim_Proceso_Costo_AISC`, `Dim_Metal_Commodity`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE MINERÍA (`_Medidas`)
- **01_Mina_ASARCO:** `Ton Movidas`, `TMS Mineral`, **`Stripping Ratio`** (`↓ bueno` vs plan), **`Disponibilidad Mecánica %`** (`↑ bueno`), **`Utilización Efectiva %`** (`↑ bueno`), `Ton/Hora Efectiva`, `Diésel (L/Ton)` (`↓ bueno`).
- **02_Planta_Metalurgia (Ponderado Obligatorio):** **`Throughput (tpd/tph)`**, **`Ley de Cabeza Ponderada`** (`SUMX(TMS*Ley)/SUM(TMS)`), **`Recuperación Metalúrgica Ponderada %`** (`Fino Producido / Fino Alimentado` — `↑ bueno`), **`Producción Fina (Oz/Lb/LCE)`**.
- **03_Costos_y_HSE:** **`Cash Cost C1 (USD/unidad)`** (`↓ bueno`), **`AISC (USD/unidad)`** (`↓ bueno`), **`Margen (Precio - AISC)`**, **`TRIFR / LTIFR`** (ICMM por 1M HH — `↓ bueno`), **`Agua Fresca (m³/TMS)`** (`↓ bueno`).
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_LeyPonderada`, `fn_AISC_PorUnidad`, `fn_BarraASARCO_SVG`)** + **Simulador What-If** de Precio Metal y Recuperación.

## 5. ERRORES SILENCIOSOS PROPIOS DE MINERÍA (ADICIONALES A LOS 20 ESCUDOS)
1. **Promediar `Ley de Cabeza` o `Recuperación %` sin ponderar por `TMS` / `Fino Alimentado`.**
2. Mezclar Toneladas Húmedas (`TMH`) con **Toneladas Métricas Secas (`TMS`)**.
3. Partir el Turno Noche (12h) en dos fechas calendario.
4. Confundir `Fino Producido` con `Fino Pagable` en el denominador de `C1 / AISC`.
5. Excluir horas-hombre de Contratistas en `TRIFR / LTIFR` (incumple norma ICMM).

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Superintendentes ven su faena/área; Contratistas solo su flota y su HSE.
- **OLS:** Proteger contratos de venta (`TC/RC`), coberturas y `C1 / AISC` a perfiles de terreno.

## 7. ARQUITECTURA UX/UI MINERÍA (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *camión minero CAEX / tajo geométrico, cristal/mineral con líneas topográficas o planta concentradora + casco HSE* + íconos de camión, mineral, planta y casco en tarjetas KPI.
- **Página 1 — Executive Mining & AISC:** 5 tarjetas KPI (Producción Fina vs Plan, C1, AISC vs Precio Metal, Recuperación %, TRIFR) + **Cascada de Costo AISC** + Producción Real vs Plan.
- **Página 2 — Operación Mina & Flota (ASARCO):** **Cascada de Tiempos ASARCO** + Matriz Flotas con **Micro-SVG** + Stripping Ratio por Fase.
- **Página 3 — Planta, Metalurgia, Agua & HSE:** Combo `Throughput` vs `Ley` y `Recuperación %` + Agua/Energía por TMS + HSE (Propios vs Contratistas) + Simulador What-If.
- **Páginas Ocultas:** **Report Page Tooltip** de Flota/Fase + **Drill-Through** a *Detalle Turno / Equipo / Mantenimiento / HSE*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
