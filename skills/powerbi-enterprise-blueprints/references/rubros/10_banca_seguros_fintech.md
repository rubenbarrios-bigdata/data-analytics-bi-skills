# PROYECTO POWER BI ENTERPRISE (2026): BANCA, SEGUROS & FINTECH (RIESGO, CARTERA & SINIESTRALIDAD)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una solución analítica de precisión financiera y regulatoria para **Banca, Seguros y Fintech** orientada a CRO, Gerencia de Crédito, Dirección Actuarial y Fraude, respondiendo:
- **Banca / Fintech:** ¿Cómo evolucionan colocación, saldo de cartera, **morosidad (NPL > 90d / PAR 30)** por cosecha (*vintage*), **NIM** y cobertura de provisiones IFRS 9?
- **Seguros:** ¿Cuál es nuestra **Siniestralidad (Loss Ratio)**, **Ratio Combinado (Combined Ratio)** y tasa de renovación por ramo y corredor?
- **Fraude:** ¿Cuál es la tasa de fraude/contracargos (*Chargeback Rate*) y el ahorro preventivo?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Riesgo Crediticio (Basilea / IFRS 9), Técnica Actuarial de Seguros & Prevención de Fraude Fintech**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA BANCA / SEGUROS / FINTECH — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona Core Bancario/Seguros/Procesador Pagos verificando snapshots semi-aditivos de cartera, cosechas (*vintage*), estadios IFRS 9, **Primas Devengadas** vs Emitidas, reservas IBNR y anonimización PII/PCI-DSS; (3) Entrega matriz de viabilidad, cuadre exacto y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA BANCA / SEGUROS / FINTECH)
- **Tablas de Hechos (`Fact_*`):** `Fact_Cartera_Creditos_Snapshot` (**Semi-Aditiva**), `Fact_Originacion_Colocaciones`, `Fact_Polizas_y_Primas` (Seguros), `Fact_Siniestros` (con `Fecha_Ocurrencia` y `Fecha_Denuncia`), `Fact_Transacciones_Fraude` (con `HoraKey`).
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (`Mes_Cosecha_Vintage`), `Dim_Hora`, `Dim_Cliente_Anonimizado` (**SCD Tipo 2** para `Rating_Riesgo`), `Dim_Producto_Financiero`, `Dim_Canal_Sucursal_Corredor`, `Dim_Tramo_Mora`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO (`_Medidas`)
- **01_Cartera_y_Riesgo (Semi-Aditivo):** **`Saldo Cartera Total`** (`LASTNONBLANK`), `Colocación ($)`, **`PAR 30 %`** (`↓ bueno`), **`NPL > 90d %`** (`↓ bueno`), **`Cobertura Provisiones %`** (`↑ bueno`), **`Costo de Riesgo (CoR %)`**, **`NIM %`**.
- **02_Seguros:** `Primas Emitidas`, **`Primas Devengadas`**, **`Siniestros Incurridos`** (`Pagados + Var Reserva + IBNR`), **`Loss Ratio %`** (`↓ bueno`), **`Expense Ratio %`**, **`Combined Ratio %`** (`< 100%` rentable — `↓ bueno`), **`Tasa Renovación %`**.
- **03_Fintech_Fraude:** **`TPV ($)`**, **`Take Rate %`**, **`Tasa Fraude (bps)`** (`↓ bueno`), **`Chargeback %`** (`↓ bueno`).
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_CombinedRatio_Estado` y `fn_BpsFormat`)** + **Matriz de Cosechas (*Vintage*)** + **Simulador What-If** de estrés de `NPL` / `Loss Ratio`.

## 5. ERRORES SILENCIOSOS PROPIOS DE BANCA / SEGUROS / FINTECH (ADICIONALES A LOS 20 ESCUDOS)
1. Sumar Saldos de Cartera o Provisiones a través de meses (estrictamente **semi-aditivos**).
2. Calcular `Loss Ratio %` sobre `Prima Emitida` en vez de **`Prima Devengada`**.
3. Mezclar `Fecha_Ocurrencia` con `Fecha_Denuncia` sin `USERELATIONSHIP` explícito.
4. No usar **`Fixed Decimal (Currency)`** provocando descuadres regulatorios.
5. Exponer PII/PCI-DSS (CBU, DNI, Tarjetas) en el modelo analítico.

## 6. SEGURIDAD (RLS / OLS — REGULATORIO)
- **RLS Dinámico:** Sucursales/Corredores ven únicamente su cartera/ramo.
- **OLS:** Proteger provisiones confidenciales, fondeo y reglas antifraude.

## 7. ARQUITECTURA UX/UI BANCA / SEGUROS / FINTECH (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *escudo de seguridad financiera/fintech, bóveda/edificio bancario minimalista o paraguas de protección aseguradora* + íconos sobrios en tarjetas KPI.
- **Página 1 — Executive Risk & Portfolio Overview:** 5 tarjetas KPI (Cartera/TPV, NPL/Combined Ratio %, Cobertura %, NIM/Loss Ratio %, Fraude bps) + Evolución 12M + Desglose por Producto/Ramo con **Micro-SVG**.
- **Página 2 — Cosechas (*Vintage*) & Tramos de Mora / Siniestralidad:** Mapa de Calor de Cosechas + Estadios IFRS 9 / Tramos Mora + Simulador What-If.
- **Página 3 — Originación, Renovaciones & Monitoreo Fraude:** Embudo de originación + Heatmap intradía (`Dim_Hora`) de fraude + Top Sucursales/Corredores.
- **Páginas Ocultas:** **Report Page Tooltip** de Producto/Ramo + **Drill-Through** a *Operaciones en Mora / Siniestros Abiertos (Anonimizados)*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
