# PROYECTO POWER BI ENTERPRISE (2026): SECTOR PÚBLICO, GOBIERNO & ONG (GOVTECH & IMPACTO SOCIAL)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma de **Gestión Pública, Transparencia, Licitaciones e Impacto Social** para Gobiernos y ONGs, respondiendo:
- ¿Cuánto del **Crédito Vigente** está **Comprometido, Devengado y Pagado** por organismo/programa?
- ¿Cuál es el volumen de reclamos ciudadanos por barrio/municipio y su **% de resolución en SLA**?
- ¿Cuántos **Beneficiarios Únicos** reciben asistencia y cuál es la eficiencia del gasto (**Program Expense Ratio**)?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Finanzas Públicas, GovTech / Datos Abiertos & Evaluación de Impacto Social**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA SECTOR PÚBLICO / ONG — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona SIGAF/Compras/Reclamos/Padrones verificando las 4 etapas sucesivas del gasto público, distinción `Beneficiarios Únicos` vs `Prestaciones`, polígonos GIS (GeoJSON), deflactor IPC y anonimización absoluta de ciudadanos; (3) Entrega matriz de viabilidad, presupuesto vigente exacto y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA GOVTECH & ONG)
- **Tablas de Hechos (`Fact_*`):** `Fact_Ejecucion_Presupuestaria`, `Fact_Compras_y_Licitaciones`, `Fact_Atencion_Ciudadana_Reclamos` (*Events in Progress*), `Fact_Programas_Beneficiarios`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (`Ejercicio_Fiscal`), `Dim_Organismo_Programa`, `Dim_Partida_Gasto`, `Dim_Territorio_GIS` (`Poblacion_Censo`, `Poligono_GeoJSON`), `Dim_Tipo_Servicio_Tramite`, `Dim_Proveedor_Estado`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO (`_Medidas`)
- **01_Finanzas_Publicas:** `Crédito Vigente`, `Comprometido`, **`Devengado`**, `Pagado`, **`% Ejecución Presupuestaria`**, `Saldo Disponible`, `Deuda Flotante %`, **`Gasto per Cápita`**.
- **02_Compras_y_ONG:** **`Ahorro en Licitaciones %`** (`↑ bueno`), **`Promedio Oferentes/Licitación`** (`↑ bueno`), `% Contratación Directa` (`↓ bueno`), **`Program Expense Ratio ONG %`** (`>= 80%` — `↑ bueno`).
- **03_Atencion_Ciudadana:** **`Beneficiarios Únicos`** (`DISTINCTCOUNT`), `Cobertura %`, **`Backlog Reclamos`** (*Events in Progress* — `↓ bueno`), **`% Resolución SLA`** (`↑ bueno`), `Días Resolución` (`↓ bueno`).
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_BrechaEjecucion_Pacing` y `fn_BadgeTransparencia_SVG`)** + Selector **Moneda Nominal vs Constante (IPC)**.

## 5. ERRORES SILENCIOSOS PROPIOS DE SECTOR PÚBLICO / ONG (ADICIONALES A LOS 20 ESCUDOS)
1. Sumar `Vigente + Comprometido + Devengado` (son etapas sucesivas del mismo presupuesto).
2. Contar `Prestaciones` como `Beneficiarios Únicos`.
3. Comparar presupuestos nominales plurianuales sin deflactar por IPC.
4. Duplicar `Poblacion_Censo` al cruzar múltiples programas en `per Cápita`.
5. Exponer identidad de beneficiarios/denunciantes en portales abiertos (`k-anonymity < 5`).

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Secretarios ven su Jurisdicción; Intendentes su Municipio; Portal Ciudadano solo agregados anonimizados.
- **OLS / Privacidad:** Bloquear padrones nominales y legajos personales.

## 7. ARQUITECTURA UX/UI SECTOR PÚBLICO & ONG (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *edificio cívico/institucional minimalista, mapa territorial conectado con comunidad o ciudad inteligente con manos solidarias* + íconos de institución, mapa y transparencia en tarjetas KPI.
- **Página 1 — Executive Governance & Presupuesto:** 5 tarjetas KPI (Crédito Vigente, % Ejecución vs Pacing, Beneficiarios Únicos, % SLA Reclamos, Ahorro Licitaciones/Program Ratio) + Barras Anidadas IBCS (`Vigente➔Comprometido➔Devengado➔Pagado`) + Curva de Ejecución.
- **Página 2 — Impacto Territorial & Atención Ciudadana:** **Mapa Coroplético Azure Maps (GeoJSON)** + Matriz Servicios con **Micro-SVG**.
- **Página 3 — Compras Públicas & Transparencia:** Licitación Pública vs Directa + Ranking Proveedores + Ahorro y Oferentes.
- **Páginas Ocultas:** **Report Page Tooltip** de Municipio/Programa + **Drill-Through** a *Partidas / Licitaciones y Reclamos Fuera de SLA*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
