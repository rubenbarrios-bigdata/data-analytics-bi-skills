# PROYECTO POWER BI ENTERPRISE (2026): FINANZAS, CONTABILIDAD & FP&A

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una solución de **Control de Gestión y Reporting Financiero (FP&A)** de precisión contable para CFO, Contraloría y Dirección General, respondiendo:
- ¿Cuál es el desempeño real del **Estado de Resultados (P&L)** —Ingresos, Margen Bruto, OPEX, **EBITDA**, EBIT y Resultado Neto— frente a **Budget**, **Forecast** y **Prior Year**?
- ¿Cuál es nuestra salud de liquidez y flujo de caja (**OCF**, **Free Cash Flow**, **Working Capital**, **DSO / DPO**)?
- ¿Qué centros de costo o sociedades explican exactamente las desviaciones presupuestarias?

**Roles:** Equipo Enterprise BI + **Controller Financiero Senior / Especialista FP&A & Estándar Internacional IBCS**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA FINANCIERA — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona Libro Mayor (`General Ledger`), Balance, Presupuesto, Forecast y Tipos de Cambio verificando: **convención de signos contables**, calendario fiscal, multimoneda (NIC 21) y eliminaciones intercompañía; (3) Entrega matriz de viabilidad, cuadre exacto (`Debe = Haber`) y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA FINANCIERO)
- **Tablas de Hechos (`Fact_*`):** `Fact_LibroMayor_Real` (1 asiento), `Fact_Presupuesto_Forecast` (Mes × Escenario × Cuenta × CentroCosto), `Fact_CuentasPorCobrar_Pagar` (AR/AP con `Rango_Antiguedad_Aging`), `Fact_TiposDeCambio` (`TC_Cierre` para Balance, `TC_Promedio` para P&L).
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (**Calendar-Based TI** para Año Fiscal `FY/FQ/FM`), `Dim_PlanCuentas` (`Naturaleza_Cuenta`, `Signo_Presentacion`), `Dim_Estructura_PyL` (`Orden_Linea`, `Es_Subtotal`, `Tipo_Formato` para matriz asimétrica P&L), `Dim_CentroCosto`, `Dim_Sociedad_Entidad`, `Dim_Escenario`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE FINANZAS (`_Medidas`)
- **01_Estado_Resultados_PyL:** `Ingresos Operativos`, `COGS`, **`Margen Bruto $ y %`**, `OPEX` (`↓ bueno`), **`EBITDA $ y %`**, `EBIT`, **`Utilidad Neta $ y %`** + Medida maestra `Importe P&L Dinámico` con **Dynamic Format Strings**.
- **02_Control_Presupuestario_FP&A (`CG_Escenarios_y_Variaciones`):** `Actual (AC)`, `Budget (BU)`, `Forecast (FC)`, `PY`, **`Variación vs Budget ($ y %)`** respetando favorabilidad financiera, **`Ejecución Presupuestaria %`**, **`Full Year Forecast`**.
- **03_Liquidez_CashFlow (Semi-Aditivo):** **`Saldo Caja Final`** (`CLOSINGBALANCEMONTH`), `OCF`, **`FCF`** (`OCF - CAPEX`), **`DSO`** (`↓ bueno`), **`DPO`**, **`Cartera Vencida > 90d`** (`↓ bueno`).
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_VariacionFavorable_Finanzas`)** + **Simulador What-If FP&A** (sensibilidad de EBITDA y FCF ante TC, volumen e inflación de OPEX).

## 5. ERRORES SILENCIOSOS PROPIOS DE FINANZAS (ADICIONALES A LOS 20 ESCUDOS)
1. Inversión errónea de signos y colores en Gastos vs Ingresos (ahorro de OPEX es **favorable/verde**).
2. Sumar cuentas de Balance (Caja, AR/AP, Deuda) a través de los meses (siempre **semi-aditivas**).
3. Usar el mismo Tipo de Cambio para P&L (TC Promedio) y Balance (TC Cierre — NIC 21).
4. Omitir Eliminaciones Intercompañía en estados consolidados.
5. Cuadre obligatorio al centavo en **`Fixed Decimal (Currency)`** contra Balance de Sumas y Saldos.

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Gerentes de Centro de Costo / Sociedad ven solo su ámbito; CFO/Contraloría ven consolidado total.
- **OLS:** Proteger cuentas detalladas de nómina ejecutiva o reservas confidenciales.

## 7. ARQUITECTURA UX/UI FINANZAS (1920×1080 · IBCS ESTRICTO · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Por defecto recomendado **Minimalista Corporativo IBCS Puro**; si el usuario elige ilustración en fondo único `1920×1080`: *analistas revisando pantallas financieras, silueta arquitectónica financiera sobria o balanza/moneda geométrica minimalista* + íconos contables finos en tarjetas KPI.
- **Página 1 — Executive P&L Summary (IBCS):** 5 tarjetas KPI (Ingresos, Margen Bruto %, EBITDA $, Margen EBITDA %, Utilidad Neta) + Cascada **Puente de EBITDA (Budget ➔ Actual)** + Matriz ejecutiva del **Estado de Resultados (P&L)** con `AC | BU | Δ$ | Δ% | PY` y micro-barras IBCS.
- **Página 2 — Control de OPEX & Centros de Costo:** Barras de desviación presupuestaria por Centro de Costo + Evolución AC vs BU vs Full Year Forecast + Tabla de mayores desvíos.
- **Página 3 — Cash Flow, Liquidez & Aging (AR/AP):** Puente de Flujo de Caja + Gráfico de Antigüedad de Cartera (*Aging*) + DSO / DPO.
- **Páginas Ocultas:** **Report Page Tooltip** de Cuenta Contable + **Drill-Through** a *Mayor Contable / Asientos y Facturas*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** con cuadre exacto en `Fixed Decimal` y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
