# PROYECTO POWER BI ENTERPRISE (2026): AGROINDUSTRIA & AGRONEGOCIOS (AGTECH)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una solución de **Gestión Agrícola y Agroindustrial** para Dirección Agropecuaria, Agrónomos y Comercialización de Granos, respondiendo:
- ¿Cuál es el **Rendimiento Ponderado (`Ton/Ha` o `qq/Ha`)** y el **Margen Bruto por Hectárea (`USD/Ha`)** por campaña, campo, lote y cultivo frente al **Rinde de Indiferencia**?
- ¿Cómo impactan los costos directos y la **pluviometría (mm)** sobre la productividad?
- ¿Qué posición comercial tenemos en stock físico, contratos *Forward* y precio promedio realizado (`USD/Ton`)?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Gestión Agropecuaria, Economía Agraria (Margen Bruto/Ha) & AgTech GIS**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA AGRO — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona ERP Rural/Clima/Acopio verificando **Campaña Agrícola** (ej. `2025/2026`), superficie física vs sembrada vs cosechada (doble cultivo), unidades físicas (`Ton/qq/Ha`), moneda `USD/Ha` y GeoJSON de lotes; (3) Entrega matriz de viabilidad, hectáreas y toneladas de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA AGRO)
- **Tablas de Hechos (`Fact_*`):** `Fact_Cosecha_y_Rendimiento`, `Fact_Costos_y_Labores`, `Fact_Comercializacion_y_Stock` (`Stock_Acopio_Ton` **Semi-Aditivo**), `Fact_Clima_Pluviometria`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (**Calendar-Based TI** para **Campaña Agrícola**), `Dim_Campo_Lote` (con `Poligono_GeoJSON` y `Tipo_Tenencia`), `Dim_Cultivo_Hibrido`, `Dim_Rubro_Insumo`, `Dim_Comprador_Acopio`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE AGRO (`_Medidas`)
- **01_Productividad:** `Superficie Física / Sembrada / Cosechada (Ha)`, **`% Superficie Lograda`**, **`Rendimiento Ponderado (Ton/Ha y qq/Ha)`** (`↑ bueno`), `Lluvia Acumulada (mm)`.
- **02_Economia_Agraria:** `Ingreso Neto (USD/Ha)`, `Costos Directos (USD/Ha)` (`↓ bueno`), **`Margen Bruto por Hectárea (USD/Ha)`** (`↑ bueno`), **`Rinde de Indiferencia (qq/Ha)`** (`↓ bueno`), **`ROI Campaña %`**.
- **03_Comercializacion:** **`Precio Realizado (USD/Ton)`** (`↑ bueno`), **`% Producción Vendida/Fijada`**, **`Stock Acopio (Ton y USD)`** (`LASTNONBLANK`).
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_ConvertirTon_A_QQ` y `fn_BrechaRinde_SVG`)** + **Simulador What-If (Matriz de Sensibilidad Precio × Rinde)**.

## 5. ERRORES SILENCIOSOS PROPIOS DE AGRO (ADICIONALES A LOS 20 ESCUDOS)
1. Calcular `Rendimiento (Ton/Ha)` con `AVERAGE` en vez de ponderado (`DIVIDE(SUM(Ton), SUM(Ha))`).
2. Duplicar Hectáreas Físicas en doble cultivo (separar `Ha Físicas` de `Ha Sembradas`).
3. Partir la campaña de verano en dos años calendario (usar eje **Campaña Agrícola**).
4. Dividir costos de siembra sobre `Ha Cosechadas` en vez de **`Ha Sembradas`**.
5. Sumar Stock de Granos entre meses (estrictamente **semi-aditivo**).

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Agrónomos/Encargados ven sus campos; Socios en aparcería ven solo sus lotes.
- **OLS:** Proteger márgenes netos, contratos financieros/hedging y precios de arrendamiento.

## 7. ARQUITECTURA UX/UI AGRO (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *espiga/cultivo estilizado con trazos de datos, drone agrícola de precisión o silueta moderna de campo y silo* + íconos de hoja, lluvia y balanza en tarjetas KPI.
- **Página 1 — Executive Campaign Overview:** 5 tarjetas KPI (Producción Ton, Rinde qq/Ha, Margen Bruto USD/Ha, Rinde Indiferencia vs Real, % Vendido) + **Mapa Azure Maps GeoJSON de Lotes** + Margen/Ha por Cultivo.
- **Página 2 — Gestión Agronómica, Costos & Clima:** Estructura Costos/Ha + Combo Lluvia vs Rinde + Matriz Lotes con **Micro-SVG**.
- **Página 3 — Comercialización, Stock & Sensibilidad:** Posición Comercial + **Matriz Sensibilidad Precio × Rinde** + Simulador What-If.
- **Páginas Ocultas:** **Report Page Tooltip** de Campo/Lote + **Drill-Through** a *Ficha Técnica de Lote*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
