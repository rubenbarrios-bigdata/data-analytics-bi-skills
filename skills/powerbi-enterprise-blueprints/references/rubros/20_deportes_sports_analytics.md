# PROYECTO POWER BI ENTERPRISE (2026): DEPORTES & SPORTS ANALYTICS (RENDIMIENTO, SCOUTING & NEGOCIO)

> **BASE ARQUITECTÓNICA OBLIGATORIA:** Este proyecto aplica íntegramente el **Estándar Enterprise Power BI v2.1** (Selector **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No** en Etapa 0, Contrato Anti-Amnesia `PROJECT_STATE.md`, **Escudo de 20 Errores Críticos Silenciosos**, **DAX 2026** con UDFs/Calculation Groups/Calendar-Based TI/Window Functions, **Design System 60–30–10 + IBCS**, **Escala Tipográfica Mandatoria 1920×1080 con piso absoluto 11 pt**, **Auditoría Blindada Etapa 7** y **Ejecución Secuencial Etapas 0 a 8**).

## 1. OBJETIVO DE NEGOCIO Y ROLES ESPECIALIZADOS
Construir una plataforma de **Sports Analytics** para Cuerpo Técnico, Scouting, Preparación Física / Medicina Deportiva y Gerencia Comercial del Club/Liga, respondiendo:
- ¿Cómo rinden equipo y jugadores en métricas normalizadas **per 90 / per 36** (`xG`, `xA`, `Goles - xG`, percentiles por posición)?
- ¿Qué jugadores tienen riesgo de lesión por sobrecarga (**ACWR — Carga Aguda 7d / Crónica 28d**)?
- ¿Qué oportunidades subvaluadas detecta el Scouting y cómo rinden **Estadio, Abonos y Matchday**?

**Roles:** Equipo Enterprise BI + **Especialista Senior en Sports Analytics (Event Data / Opta / StatsBomb), Sports Science (GPS) & Sports Business**.

## 2. ETAPA 0 OBLIGATORIA (AUDITORÍA SPORTS ANALYTICS — ⛔ STOP & WAIT)
Antes de construir: (1) Verifica herramientas, MCPs, permisos y confirma **Modo A/B/C**, **Estilo Visual A/B/C/D** e **Ilustración Temática Sí/No**; (2) Inspecciona Event Data (coordenadas `X, Y`), Tracking/GPS, Scouting y Ticketing verificando escala exacta del campo (`0–100` vs `0–120×80`), temporada deportiva, filtro de minutos mínimos para `per 90` y confidencialidad médica; (3) Entrega matriz de viabilidad, totales de control y **detente a esperar autorización**.

## 3. MODELO DIMENSIONAL ESPECIALIZADO (ESQUEMA ESTRELLA SPORTS ANALYTICS)
- **Tablas de Hechos (`Fact_*`):** `Fact_Eventos_Partido` (coordenadas X/Y, `xG`, `xA`), `Fact_Estadisticas_Jugador_Partido`, `Fact_Carga_Fisica_GPS`, `Fact_Ticketing_y_Negocio_Club`.
- **Dimensiones Conformadas (`Dim_*`):** `Dim_Calendario` (`Temporada_Deportiva`, `Jornada`), `Dim_Jugador` (**SCD Tipo 2**, `Posicion_Principal`, `Valor_Mercado_EUR`, `Foto_URL`), `Dim_Partido`, `Dim_Sector_Estadio`, `Dim_Tipo_Evento`.

## 4. CATÁLOGO DE KPIs Y DAX 2026 ESPECÍFICO DE DEPORTES (`_Medidas`)
- **01_Rendimiento_Tactico:** `Goles/Puntos`, `xG`, **`Goles - xG`**, `xA`, **`Métricas per 90`** (con parámetro de minutos mínimos), **`Percentiles de Scouting (0–100)`** particionados por posición (`RANK` / `PERCENTILEX.INC`), `PPG`.
- **02_Sports_Science:** **`Carga Aguda (7d)`**, **`Carga Crónica Semanal (28d)`**, **`ACWR`** (óptimo `0.80–1.30`, alerta lesión `> 1.50`), **`Disponibilidad Plantel %`** (`↑ bueno`).
- **03_Negocio_Matchday:** **`Ocupación Estadio %`**, **`Matchday ARPU`**, **`Show-Up Rate Abonados %`**.
- **04_DAX_Avanzado_2026:** **DAX UDF (`fn_Per90_Seguro`, `fn_PercentilPosicion` y `fn_BarraPercentil_SVG`)**.

## 5. ERRORES SILENCIOSOS PROPIOS DE SPORTS ANALYTICS (ADICIONALES A LOS 20 ESCUDOS)
1. Omitir umbral de minutos mínimos en métricas `per 90` (suplentes con 5 min rompen rankings).
2. Mezclar posiciones al calcular percentiles de Scouting.
3. Ejes descalibrados en Mapas de Tiros X–Y sobre imagen de cancha.
4. Sumar `Valor_Mercado_EUR` entre temporadas (estrictamente **semi-aditivo**).
5. Calcular carga crónica 28d solo sobre días con entrenamiento en vez de las 4 semanas calendario.

## 6. SEGURIDAD (RLS / OLS)
- **RLS Dinámico:** Cuerpo Técnico/Scouting ven rendimiento; Área Médica ve GPS/lesiones; Comercial ve Ticketing.
- **OLS:** Proteger diagnósticos médicos y salarios/cláusulas de jugadores.

## 7. ARQUITECTURA UX/UI SPORTS ANALYTICS (1920×1080 · IBCS · ESCALA >= 11 PT)
- **Identidad Visual & Ilustración Temática Opcional (a elegir en Etapa 0):** Motivos sugeridos en fondo único `1920×1080`: *cancha/estadio táctico con líneas geométricas, silueta deportiva dinámica o trofeo/cronómetro* + íconos de campo, cronómetro y estadio en tarjetas KPI.
- **Página 1 — Match & Season Performance Hub:** 5 tarjetas KPI (Win %/PPG, Goles vs xG, xGA, Disponibilidad %, Ocupación Estadio %) + **Shot Map X–Y sobre fondo SVG de cancha** + Media móvil `xG vs xGA`.
- **Página 2 — Scouting & Comparador (Percentiles):** Comparador Jugador A vs B + **Barras de Percentiles (0–100) en Micro-SVG** + Scatter Edad/Valor vs Rendimiento.
- **Página 3 — Sports Science (ACWR) & Matchday:** Semáforo del Plantel `ACWR` + Evolución Aguda/Crónica + Ocupación por Sector.
- **Páginas Ocultas:** **Report Page Tooltip** de Jugador + **Drill-Through** a *Ficha Scouting 360°*.

## 8. EJECUCIÓN POR ETAPAS (0 A 8)
Ejecuta secuencialmente las **Etapas 0 a 8** actualizando `PROJECT_STATE.md`, aplicando la **Auditoría Blindada (Etapa 7)** y Pre-Check Tipográfico `fontSize >= 11`. **Inicia únicamente por la Etapa 0 y detente.**
