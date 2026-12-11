# PROYECTO POWER BI ENTERPRISE (2026): SALUD, CLÍNICAS & HOSPITALES (HEALTHCARE)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma de **Inteligencia Clínica, Operativa y Financiera Hospitalaria** orientada a Dirección Médica, Operaciones Clínicas y Finanzas de Salud, respondiendo:
- ¿Cuál es la **Tasa de Ocupación de Camas**, **Estancia Media (ALOS)** y **Tiempos de Espera en Guardia por Triage**?
- ¿Cuál es la **Tasa de Reingreso 30d**, **No-Show %** en consultorios y calidad asistencial?
- ¿Cómo evolucionan la facturación y los **débitos/rechazos de aseguradoras (Denial Rate %)**?

**Roles:** Equipo Enterprise BI + **Consultor Senior en Gestión Hospitalaria, Clinical Analytics & Cumplimiento de Privacidad Médica (HIPAA / PHI)**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA SALUD — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona HIS/EHR/Facturación verificando **anonimización estricta de PHI/PII**, fechas/horas exactas de ingreso/egreso (*Events in Progress*), capacidad diaria de camas habilitadas, escalas de Triage y liquidaciones de financiadores; (3) Entrega matriz de viabilidad, totales de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA SALUD)
- **Tablas de Hechos (`Fact_*`):** `Fact_Internaciones_Episodios` (*Events in Progress*), `Fact_Camas_Disponibilidad` (Fecha × Sede × Unidad), `Fact_Consultas_y_Urgencias` (con `HoraKey` y `Nivel_Triage`), `Fact_Facturacion_Salud`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario`, `Dim_Hora`, `Dim_Sede_Unidad`, `Dim_Especialidad_Medico`, `Dim_Diagnostico_CIE10`, `Dim_Financiador`, `Dim_Triage`, `Dim_Paciente_Anonimizado` (**0 datos PII**).

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE SALUD (`_Medidas`)
- **01_Capacidad_Hospitalaria (*Events in Progress*):** **`Pacientes-Día`**, **`Tasa Ocupación Camas %`** (óptimo 75%–85%; alerta >90%), **`ALOS (Estancia Media — egresos cerrados)`** (`↓ bueno`), **`Giro Cama`**.
- **02_Urgencias_y_Consultorios:** **`Espera en Guardia por Triage (Min)`** (`↓ bueno`), **`% Cumplimiento SLA Triage`** (`↑ bueno`), **`LWBS %`** (`↓ bueno`), **`No-Show %`** (`↓ bueno`), **`Utilización Quirófanos %`**.
- **03_Calidad_y_Financiadores:** **`Reingreso No Programado 30d %`** (`↓ bueno`), `Facturación Total`, **`Denial Rate % (Débitos)`** (`↓ bueno`), **`Días Promedio Cobro Aseguradora`** (`↓ bueno`).
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_Minutos_HHMM` y `fn_AlertaOcupacion_SVG`)** + protección **`k-anonymity < 5 pacientes`** en diagnósticos sensibles.

## 5. ERRORES SILENCIOSOS PROPIOS DE SALUD (ADICIONALES A LOS 20 ESCUDOS)
1. Calcular Ocupación contando solo ingresos del día (usar **`Events in Progress`** para `Pacientes-Día`).
2. Incluir pacientes aún internados en el cálculo de `ALOS` (calcular sobre egresos cerrados).
3. Exponer PHI/PII de pacientes en Tooltips o Drill-Through.
4. Promediar tiempos de espera mezclando Triage Nivel 1 (Rojo) con Nivel 5 (Azul).
5. Sumar `Camas_Disponibles` mensuales en vez de multiplicar por días reales.

## 6. SEGURIDAD (RLS / OLS & PRIVACIDAD CLÍNICA)
- **RLS Dinámico:** Directores de Sede ven su Sede; Jefes de Servicio ven su Especialidad/Unidad.
- **OLS / Compliance:** Separar datos financieros de perfiles clínicos; anonimización estricta PHI/HIPAA.

## 7. ARQUITECTURA UX/UI SALUD (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *ambulancia de emergencia moderna, equipo médico/doctores en banner superior o estetoscopio/pulso cardíaco minimalista* + íconos de ambulancia, cruz médica y cama en tarjetas KPI.
- **Página 1 — Hospital Operations Executive View:** 5 tarjetas KPI (Ocupación Camas %, ALOS, Espera Guardia Triage Crítico, Reingreso 30d %, Denial Rate %) + Evolución Ocupación vs Capacidad + Matriz Unidades con **Micro-SVG**.
- **Página 2 — Urgencias (Guardia) & Consultorios:** Heatmap `Día × Dim_Hora` de Guardia + SLA por Triage + Ranking Especialidades por No-Show %.
- **Página 3 — Calidad Clínica & Revenue Cycle:** Top Diagnósticos CIE-10 por ALOS y Reingreso + Financiadores (Denial Rate % y Días Cobro).
- **Páginas Ocultas:** **Report Page Tooltip** de Unidad/Especialidad + **Drill-Through** a *Episodios Anonimizados / Facturas Debitadas*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
