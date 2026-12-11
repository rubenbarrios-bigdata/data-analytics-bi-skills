# PROYECTO POWER BI ENTERPRISE (2026): ATENCIÓN AL CLIENTE, CONTACT CENTER & CUSTOMER EXPERIENCE (CX)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma omnicanal de **Contact Center Operations (WFM) y Customer Experience (CX)** para Director de CX, Operaciones de Call Center y Calidad, respondiendo:
- ¿Cumplimos el **Service Level (SL — ej. 80/20)**, **ASA**, **Tasa de Abandono %** y dotación en intervalos de 30 minutos (`Dim_Hora`)?
- ¿Cuál es el **AHT (`Talk + Hold + ACW`)**, **FCR %**, recontacto a 7d y **Ocupación / Adherencia WFM**?
- ¿Cómo evolucionan **NPS**, **CSAT %** y **CES** por canal y motivo de contacto?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Contact Center Operations (COPC / WFM / Erlang-C) & Voice of the Customer (CX)**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA CONTACT CENTER / CX — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona ACD/CCaaS (Genesys/Connect/Zendesk) y encuestas verificando granularidad (interacción vs transferencia), **Abandonos Cortos (`< 5 seg`)** excluidos de SLA (COPC), tiempos en segundos y reglas FCR; (3) Entrega matriz de viabilidad, interacciones ofrecidas/atendidas de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA CONTACT CENTER & CX)
- **Tablas de Hechos (`Fact_*`):** `Fact_Interacciones_Omnicanal` (1 contacto con `HoraKey_Intervalo30m`, tiempos en seg, `Atendida_Dentro_SLA`, `Es_FCR`), `Fact_Encuestas_CX_VoC` (NPS/CSAT/CES), `Fact_WFM_Agentes_Intervalo`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario`, **`Dim_Hora` (intervalos de 15/30 min)**, `Dim_Agente_Equipo` (**SCD Tipo 2**), `Dim_Canal`, `Dim_Cola_Skill`, `Dim_Tipificacion_Motivo` (`Es_Evitable`).

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO (`_Medidas`)
- **01_SLA_y_Demanda:** `Ofrecidos`, `Atendidos`, **`SLA % (80/20)`** (`↑ bueno`), **`Abandono %`** (excl. Short Abandons — `↓ bueno`), **`ASA`** (segundos con **Dynamic Format `mm:ss`** — `↓ bueno`), **`Contención Bot/IVR %`** (`↑ bueno`).
- **02_Eficiencia_WFM:** **`AHT / TMO`** (`mm:ss` — `↓ bueno` balanceado con FCR/CSAT), **`FCR %`** (`↑ bueno`), **`Recontacto 7d %`** (`↓ bueno`), **`Ocupación %`** (óptimo 80–88%), **`Adherencia %`**, **`Costo/Contacto`** (`↓ bueno`).
- **03_CX:** **`NPS`** (`% Promotores - % Detractores`), **`CSAT %`** (`% Top-2 Box`), **`CES`**, `Tasa Respuesta %`.
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_Segundos_A_MMSS`, `fn_CalcularNPS`, `fn_BadgeSLA_SVG`)** + **Simulador What-If** de AHT y Contención Bot.

## 5. ERRORES SILENCIOSOS PROPIOS DE CONTACT CENTER / CX (ADICIONALES A LOS 20 ESCUDOS)
1. Formatear `AHT`/`ASA` como texto (`FORMAT`) en la medida base impidiendo graficarlo (guardar en segundos numéricos + **Dynamic Format String**).
2. Promediar `AHT` o `SLA %` por intervalo/cola sin ponderar por volumen.
3. Penalizar el SLA incluyendo *Short Abandons* (`< 5 seg`).
4. Optimizar `AHT` sin cruzarlo con `FCR %` y `CSAT %`.
5. Calcular `NPS` o `CSAT %` como promedio simple.

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Supervisores ven su equipo; Proveedores BPO ven solo su Site.
- **OLS / PII:** Ocultar teléfonos, nombres y transcripciones con PII.

## 7. ARQUITECTURA UX/UI CONTACT CENTER / CX (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *headset/auriculares modernos con ondas de voz, agente omnicanal estilizado o burbujas de chat y estrellas CX* + íconos de headset, reloj y sonrisa en tarjetas KPI.
- **Página 1 — Contact Center Operations Control:** 5 tarjetas KPI (SLA %, Abandono %, ASA, AHT, FCR %) + **Curva Intradía 30 min (`Dim_Hora`)** Ofrecidos vs SLA/Abandono + Desempeño por Canal.
- **Página 2 — Voice of the Customer & Motivos Evitables:** Evolución NPS/CSAT/CES + Pareto de Motivos Evitables + Matriz Colas/BPO con **Micro-SVG**.
- **Página 3 — Agentes, WFM & Simulador:** Scatter **Cuadrante `AHT` vs `FCR % / CSAT %`** + Adherencia/Ocupación + Simulador What-If.
- **Páginas Ocultas:** **Report Page Tooltip** de Cola/Supervisor + **Drill-Through** a *Ficha de Agente / Detractores*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
