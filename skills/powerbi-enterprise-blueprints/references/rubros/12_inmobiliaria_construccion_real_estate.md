# PROYECTO POWER BI ENTERPRISE (2026): INMOBILIARIA, CONSTRUCCIÓN & REAL ESTATE

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una solución de **Real Estate, Desarrollo Inmobiliario, Obra y Asset Management** para Desarrolladoras, REITs y Constructoras, respondiendo:
- **Desarrollo & Ventas:** ¿Cuál es la **Tasa de Absorción Mensual**, **Precio/m² Ponderado**, stock remanente y flujo de cobranzas?
- **Obra:** ¿Cómo avanza el **% Avance Físico** vs **% Avance Financiero / Certificaciones** y el **Costo Real/m²**?
- **Rentas:** ¿Cuál es nuestra **Ocupación / Vacancia %**, **NOI**, **Cap Rate %** y **WALT**?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Finanzas Inmobiliarias, Control de Obra & Asset Management**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA REAL ESTATE — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona ERP Inmobiliario/CRM/Obra verificando unidad de superficie (`m² propios` vs `totales`), multimoneda/índices (USD, CAC, IPC), reservas vs boletos firmados y estados de inventario; (3) Entrega matriz de viabilidad, $m^2$ totales y cartera de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA REAL ESTATE)
- **Tablas de Hechos (`Fact_*`):** `Fact_Ventas_Unidades`, `Fact_Obra_Certificaciones`, `Fact_Rentas_y_Ocupacion` (**Semi-Aditiva** en ocupación/GLA), `Fact_Cobranzas_Cuotas`, `Fact_Indices_Actualizacion` (TC/CAC/IPC).
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario`, `Dim_Proyecto_Emprendimiento` (`Tipo_Activo`, `Lat/Long`), `Dim_Unidad` (`Torre`, `Piso`, `Tipologia`, `M2_Propios`), `Dim_Rubro_Obra`, `Dim_Broker_Canal`, `Dim_Inquilino_Comprador`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE REAL ESTATE (`_Medidas`)
- **01_Comercial:** `Ventas Totales ($)`, `$m^2$ Vendidos`, **`Precio/m² Ponderado`** (`DIVIDE(SUM(Precio), SUM(M2))`), **`% Vendido`**, **`Absorción Mensual`**, **`Meses de Stock`** (`↓ bueno`).
- **02_Obra:** **`% Avance Físico Ponderado`** vs **`% Avance Financiero`**, **`Costo Real/m²`** vs Presupuesto (`↓ bueno`), `Desvío Obra ($ y %)`.
- **03_Asset_Management (Semi-Aditivo):** **`Ocupación %`** (`LASTNONBLANK`), **`Vacancia %`** (`↓ bueno`), **`NOI`**, **`Cap Rate %`**, **`WALT (Años)`**.
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_PrecioM2_Moneda` y `fn_EstadoObra_SVG`)** + **Simulador What-If** de Margen/Cap Rate variando `Precio/m²` y `Costo Obra/m²`.

## 5. ERRORES SILENCIOSOS PROPIOS DE REAL ESTATE (ADICIONALES A LOS 20 ESCUDOS)
1. Calcular `Precio/m²` con `AVERAGE` en vez de promedio ponderado por superficie.
2. Sumar `M2_GLA` o `Unidades_Disponibles` entre meses (estrictamente **semi-aditivos**).
3. Mezclar `m² propios` con `m² totales` (áreas comunes/cocheras).
4. Incluir reservas caídas dentro de ventas efectivas.
5. Sumar certificaciones de obra en monedas/índices distintos sin tabla de conversión efectiva.

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Brokers ven solo sus ventas y stock disponible; Jefes de Obra ven sus proyectos; Socios ven sus emprendimientos.
- **OLS:** Ocultar costos reales de obra y márgenes de desarrollo a brokers externos.

## 7. ARQUITECTURA UX/UI REAL ESTATE (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *skyline arquitectónico minimalista, edificio/plano isométrico 3D o casco/grúa de obra estilizada* + íconos de edificio, llave y plano en tarjetas KPI.
- **Página 1 — Executive Portfolio Real Estate:** 5 tarjetas KPI (Ventas $, Precio/m², % Vendido/Ocupación %, Desvío Obra %, NOI/Cap Rate %) + **Mapa Azure Maps** de proyectos + Evolución Absorción y Cobranzas.
- **Página 2 — Comercial, Inventario & Cobranzas:** Matriz Tipologías con **Micro-SVG** + Cobranzas Pactadas vs Cobradas + Simulador What-If.
- **Página 3 — Control de Obra & Rentas:** Avance Físico vs Financiero por Rubro + Perfil de Vencimiento de Alquileres (*Lease Expiration Schedule*) + NOI.
- **Páginas Ocultas:** **Report Page Tooltip** de Proyecto + **Drill-Through** a *Grilla de Unidades / Certificaciones*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
