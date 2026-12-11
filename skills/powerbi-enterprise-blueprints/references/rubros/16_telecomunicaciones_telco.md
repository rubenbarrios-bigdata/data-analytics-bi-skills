# PROYECTO POWER BI ENTERPRISE (2026): TELECOMUNICACIONES (TELCO — ARPU, CHURN & CALIDAD DE RED)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una solución comercial y técnica para **Operadores Telco (Móvil, Fibra FTTH, TV, B2B)** orientada a Dirección Comercial, CVM/Retención y NOC, respondiendo:
- ¿Cómo evolucionan el parque activo (**Net Adds**) y la **Portabilidad Numérica (Port-In vs Port-Out)** frente a competidores?
- ¿Cuál es nuestro **ARPU / AMPU**, **Churn Mensual %** (Voluntario vs Mora) y **Save Rate %**?
- ¿Qué celdas/nodos sufren congestión o **Drop Call Rate** disparando el Churn por zona?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Telco CVM, Retención/Portabilidad & Calidad de Red (NOC / RAN)**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA TELCO — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona BSS/OSS/Portabilidad/NOC verificando definición de suscriptor activo Prepago (`RGU`), separación de servicios vs venta de equipos, anonimización de `MSISDN` y pre-agregación de CDRs en SQL/Fabric (**Direct Lake / Incremental**); (3) Entrega matriz de viabilidad, parque activo exacto y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA TELCO)
- **Tablas de Hechos (`Fact_*`):** `Fact_Parque_y_Facturacion_Mensual` (**Semi-Aditiva** en Parque), `Fact_Portabilidad`, `Fact_Calidad_Red_NOC` (con `HoraKey`), `Fact_Reclamos_y_Retencion`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario`, `Dim_Hora` (*Busy Hour*), `Dim_Plan_Servicio` (`Es_Convergente_Bundle`), `Dim_Zona_Nodo_Celda` (`Tecnologia` 4G/5G/FTTH, `Lat/Long`), `Dim_Canal_Venta`, `Dim_Operador_Competidor`, `Dim_Motivo_Churn`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE TELCO (`_Medidas`)
- **01_Parque (Semi-Aditivo):** **`Parque Activo Final (RGU)`** (`LASTNONBLANK`), `Parque Promedio`, **`Net Adds`** (`↑ bueno`), **`Saldo Neto Portabilidad`** (`Port-In - Port-Out` — `↑ bueno`), `Ratio Port-In/Out`.
- **02_Rentabilidad_y_Churn:** **`ARPU`** (`Ingresos Servicio / Parque Promedio` — `↑ bueno`), **`AMPU`**, **`Churn Mensual %`** (Voluntario vs Mora — `↓ bueno`), **`Save Rate %`** (`↑ bueno`), `Penetración Convergente %`.
- **03_Red_NOC:** **`Disponibilidad Red %`** (`↑ bueno`), **`Drop Call Rate %`** (`↓ bueno`), **`Velocidad Download (Mbps)`**, **`Latencia (ms)`** (`↓ bueno`), **`% Nodos Congestionados`** (`↓ bueno`).
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_ARPU_Seguro` y `fn_EstadoRed_SVG`)** + **Simulador What-If** de impacto de Churn/ARPU.

## 5. ERRORES SILENCIOSOS PROPIOS DE TELCO (ADICIONALES A LOS 20 ESCUDOS)
1. Sumar `Parque Activo` a través de los meses (estrictamente **semi-aditivo**).
2. Incluir venta de equipos/celulares dentro del cálculo de **`ARPU`**.
3. Contar migraciones internas (Prepago➔Pospago) como Churn total de la empresa.
4. Cargar CDRs crudos sin pre-agregar (colapsa VertiPaq).
5. Exponer `MSISDN` (teléfonos reales) o DNI sin anonimizar (`Subscriber_Hash_ID`).

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Directores Regionales y Canales ven su territorio; NOC ve sus clústeres.
- **OLS:** Proteger márgenes de interconexión, subsidios y tarifas B2B confidenciales.

## 7. ARQUITECTURA UX/UI TELCO (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *torre 5G con ondas de señal, red de fibra óptica luminosa o smartphone con conectividad satelital* + íconos de señal, router y teléfono en tarjetas KPI.
- **Página 1 — Telco Executive CVM Overview:** 5 tarjetas KPI (Parque RGU, Net Adds, ARPU, Churn %, Disponibilidad Red %) + Cascada de Parque + Evolución ARPU vs Churn %.
- **Página 2 — Portabilidad, Retención & Convergencia:** Matriz Competitiva Port-In/Port-Out con **Micro-SVG** + Save Rate % + Churn Monoproducto vs Convergente.
- **Página 3 — Calidad Red (NOC) & Impacto en Churn:** **Mapa Azure Maps** de Nodos/Celdas + Curva *Busy Hour* (`Dim_Hora`) + Scatter Calidad Red vs Churn por Zona.
- **Páginas Ocultas:** **Report Page Tooltip** de Zona/Plan + **Drill-Through** a *Nodos Degradados / Canales*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
