# MASTER SKILLS MANIFEST & BLUEPRINT
## Suite Oficial de Data Analytics & BI Skills

**Propietario / Autor:** Rubén David Barrios Bello  
**Perfil Profesional:** Data Analyst & BI Developer (Analítica de Datos, Business Intelligence, DevOps para BI y Analítica Digital)  
**Fecha de Emisión:** Noviembre 2026  
**Repositorio Local:** `C:\Users\ismar\OneDrive\Documents\Repositorios\antigravity-data-bi-skills`  
**Ubicación Global de Skills (Antigravity):** `C:\Users\ismar\.gemini\config\skills\`  

---

## 1. REGLAS FUNDAMENTALES DE IMPLEMENTACIÓN (MANDATORIO)

Al abrir una nueva ventana o sesión en este repositorio, el agente **DEBE SEGUIR ESTRICTAMENTE ESTAS 4 REGLAS**:

1. **SIN INVENTAR NADA:** Todo el contenido de cada skill debe estar 100% fundamentado en los programas de estudio, lecciones, certificaciones y proyectos reales guardados en la carpeta `docs/` y en este manifiesto.
2. **CREACIÓN UNA A UNA:** Nunca crear múltiples skills de golpe. Desarrollar la Skill 1 de forma completa y profunda, validarla con el usuario, y solo tras su confirmación avanzar a la siguiente.
3. **DOBLE DESTINO (ORDENADOR Y GITHUB):**
   - **Local para GitHub:** `skills/<skill_name>/` (dentro de este repositorio, con su `SKILL.md`, `references/`, `scripts/` y `examples/`).
   - **Global para Antigravity:** `C:\Users\ismar\.gemini\config\skills/<skill_name>/` (para que el agente las cargue automáticamente en cualquier proyecto futuro).
4. **ESTRUCTURA ESTÁNDAR DE CADA SKILL:**
   Cada skill debe contener:
   - `SKILL.md`: Metadata YAML frontal (`name`, `description`), directrices operativas, árboles de decisión, flujos de trabajo paso a paso, antipatrones a evitar y reglas de verificación.
   - `references/`: Guías de sintaxis rápida, checklists y documentación técnica de apoyo.
   - `scripts/`: Scripts en Python/PowerShell/SQL reutilizables listos para ejecutar.
   - `examples/`: Plantillas de código reales o configuraciones probadas.

---

## 2. INVENTARIO COMPLETO DE LAS 11 SKILLS CONSTRUIDAS

```mermaid
flowchart TD
    subgraph INGESTION_TRACKING["1. Captura y Tracking Web"]
        S1["1. digital-analytics-ga4-gtm<br/>(Analytics Way)"]
    end

    subgraph DATA_ENGINEERING_CORE["2. Programación, Persistencia y Transformación"]
        S2["2. python-sql-data-automation<br/>(Talento Tech C1)"]
        S7["7. dbt-bi-data-modeling<br/>(Retail Real Project)"]
    end

    subgraph ANALYTICS_ML["3. Análisis, EDA y Machine Learning"]
        S4["4. python-data-analytics-eda<br/>(Talento Tech C3)"]
        S5["5. machine-learning-business-analytics<br/>(Talento Tech C4)"]
        S9["9. expert-data-analytics-visualization-ai<br/>(DataBoosters Academy - 7 Tools + AI)"]
    end

    subgraph BI_STORYTELLING["4. Business Intelligence y Visualización"]
        S3["3. bi-consulting-looker-studio<br/>(Talento Tech C2)"]
        S8["8. powerbi-developer-pbip<br/>(Retail Real Project)"]
        S10["10. powerbi-enterprise-blueprints<br/>(Enterprise 2026 · 28 Rubros)"]
        S11["11. powerbi-data-app-design-system<br/>(Data App UI · 6 Arquetipos WCAG)"]
    end

    subgraph DEVOPS_FABRIC["5. CI/CD y Gobernanza Empresarial"]
        S6["6. powerbi-devops-fabric<br/>(Vicente Magallanes - MVP)"]
    end

    S1 --> S7
    S2 --> S4 --> S5
    S7 --> S8
    S8 --> S6
    S8 -.-> S10
    S10 --> S11
    S10 --> S6
    S3 -.-> S8
    S9 -.-> S4
    S9 -.-> S8
```

---

## 3. DETALLE CURRICULAR Y EVIDENCIA DOCUMENTAL POR SKILL

### SKILL 1: `digital-analytics-ga4-gtm`
* **Fuente Oficial:** Certificación Analytics Way (Lorena Flores Saldías – Google Certified Educator). Emitido: 31/08/2026. Documento: `docs/Certificado_AnalyticsWay_GA4_GTM.png`.
* **39 Lecciones Prácticas Acreditadas:**
  1. ¿Qué es la Analítica Digital?
  2. Herramientas principales del ecosistema digital.
  3. Identificación de Objetivos de Negocio y KPIs.
  4. Creación de cuenta GA4, propiedad y flujo de datos (Web / App).
  5. Interfaz de Administrador y configuración de retención de datos.
  6. Instalación técnica de GA4 mediante Google Tag Manager (GTM).
  7. Definición de qué medir (Arquitectura de eventos).
  8. Plan de Medición corporativo (Measurement Plan).
  9. Dimensiones y Métricas (Alcance: Evento, Usuario, Sesión, Ítem).
  10. Tipos de eventos: Recogidos automáticamente, Medición mejorada, Recomendados y Personalizados.
  11. Eventos personalizados, variables de capa de datos (DataLayer) y parámetros.
  12. Creación de Reportes Personalizados en Exploraciones de GA4.
  13. Exportación y compartición de informes.
  14. Creación de Segmentos y Audiencias avanzadas.
  15. Introducción a la Analítica de E-commerce.
  16. Guía de Implementación Técnica (GIT) de E-commerce.
  17. Análisis exhaustivo del DataLayer de E-commerce (view_item_list, view_item, add_to_cart, begin_checkout, purchase).
  18. Configuración de Eventos de E-commerce en GTM.
  19. Plantilla de Contenedor de GTM preconfigurado.
  20. Adaptación para CMS: WooCommerce, Shopify, Magento.
  21. Variables y eventos con Custom JavaScript en GTM.
  22. Parámetros UTM y modelos de atribución en GA4.
  23. Integración del Píxel de Meta (Facebook Ads) vía GTM.
  24. Configuración de conversiones de Google Ads vía GTM.
  25. Interpretación de métricas y extracción de insights de negocio.
  26. Checklist de migración definitiva UA -> GA4.
  27. Conexión nativa de GA4 con Looker Studio.
  28. Gráficos principales en Looker Studio para GA4.
  29. Estilos, formas y temas ejecutivos en Looker Studio.
  30. Plantillas prediseñadas en Looker Studio.
  31. Caso Práctico 1: Tienda Online de Ropa (E-commerce B2C).
  32. Caso Práctico 2: Tienda Online de Productos Físicos.
  33. Caso Práctico 3: Sitio Web Corporativo (Captación de Leads / Formularios).
  34. Consent Mode v2: Marco regulatorio de privacidad europeo (EEA/GDPR).
  35. Consent Mode v2: Modo Básico vs Modo Avanzado.
  36. Consent Mode v2: Implementación técnica en GTM con CMPs (Cookiebot / Iubenda).
  37. GTM Server-Side: Introducción a la medición desde el servidor (First-party context).
  38. GTM Server-Side: Configuración del contenedor de servidor en Cloud Run / App Engine.
  39. GTM Server-Side: Envío de eventos desde el cliente hacia el servidor y despacho a GA4.

---

### SKILL 2: `python-sql-data-automation`
* **Fuente Oficial:** Talento Tech – Ministerio de Educación de la Ciudad de Buenos Aires. 80 horas reloj. Julio 2026. Documento: `docs/Talento_Tech_Iniciacion_Python.pdf` y `docs/Certificado_TalentoTech_Python.jpg`.
* **Contenido Temático (16 Clases / Cuatrimestre 1):**
  - Sintaxis fundamental, tipos de datos, estructuras de control (`if/elif/else`, bucles `for`, `while`).
  - Colecciones estructuradas: Listas, Tuplas, Diccionarios y Conjuntos. Métodos y comprensión de listas.
  - Modularidad: Definición de funciones (`def`), parámetros opcionales, `*args`, `**kwargs`, ámbito de variables.
  - Creación de módulos propios, organización de paquetes y reutilización de código.
  - Módulos estándar (`datetime`, `os`, `sys`, `random`) y librerías de consola (`colorama`).
  - Persistencia de datos: Lectura y escritura de archivos de texto y CSV.
  - Base de Datos SQLite3: Conexión con `sqlite3`, creación de tablas DDL, transacciones seguras (commit/rollback).
  - Operaciones CRUD completas (Create, Read, Update, Delete) con consultas parametrizadas obligatorias (prevención estricta de Inyección SQL).
  - Proyecto Integrador: Sistema modular por capas de automatización y gestión de datos con CLI.

---

### SKILL 3: `bi-consulting-looker-studio`
* **Fuente Oficial:** Talento Tech – Ministerio de Educación de la Ciudad de Buenos Aires. 80 horas reloj. Noviembre 2026. Plan de Estudios 2026 (20 semanas / 16 clases). Documentos: `docs/Talento_Tech_Consulting_BI.pdf`, `docs/Business_Intelligence_Certificación.pdf` y `docs/Certificado_Business_Intelligence_TalentoTech.png`.
* **Contenido Temático (Cuatrimestre 2):**
  - Introducción al Business Intelligence y rol del consultor de datos. Alineación de objetivos de negocio con métricas clave.
  - Ética y Seguridad de Datos: Privacidad, anonimización, cumplimiento normativo y gobernanza.
  - Obtención y Calidad de Datos: Identificación de fuentes, consistencia, completitud y validación.
  - Preparación y Modelado en Hojas de Cálculo (Google Sheets avanzado): Fórmulas matriciales, tablas dinámicas, cruce de datos (`BUSCARV`, `INDEX/MATCH`, `QUERY`).
  - Estadística Descriptiva Básica aplicada al negocio: Medidas de tendencia central, dispersión, percentiles y distribuciones.
  - Creación de Reportes e Informes Ejecutivos.
  - Diseño de Dashboards Interactivos en Looker Studio: Filtros dinámicos, controles de parámetros, campos calculados (`CASE WHEN`).
  - Reducción de la Carga Cognitiva y Principios Gestalt aplicados al diseño de dashboards.
  - Storytelling con Datos: Estructura narrativa (contexto, conflicto, resolución), presentación de hallazgos ejecutivos a directivos con Google Slides.
  - Proyecto Integrador de Consultoría BI: Caso de negocio integral de extremo a extremo.

---

### SKILL 4: `python-data-analytics-eda`
* **Fuente Oficial:** Talento Tech – Plan de Estudios 2025 (1 cuatrimestre / 16 clases). Documento: `docs/Talento_Tech_Data_Analytics.pdf`.
* **Contenido Temático (Cuatrimestre 3):**
  - Entorno de trabajo analítico en Google Colab y Jupyter Notebooks.
  - Computación Numérica con **NumPy**: Arrays multidimensionales, vectorización, broadcasting y operaciones matriciales.
  - Manipulación y Wrangling de Datos con **Pandas**: `Series`, `DataFrame`, indexación avanzada, selección, filtrado y máscaras booleanas.
  - Limpieza de Datos: Detección y tratamiento de valores nulos (`NaN`), duplicados, conversión de tipos de datos y manejo de fechas.
  - Agrupaciones y Transformaciones: `groupby()`, `agg()`, tablas pivote (`pivot_table()`), combinaciones (`merge()`, `concat()`).
  - Análisis Exploratorio de Datos (EDA): Estadísticas univariadas, bivariadas y multivariadas. Matrices de correlación (Pearson, Spearman).
  - Visualización Estática: **Matplotlib** y **Seaborn** (histogramas, boxplots, diagramas de dispersión, heatmaps de correlación, pairplots).
  - Visualización Interactiva: **Plotly Express** para gráficos exploratorios interactivos con tooltips y zoom.
  - Proyecto Integrador: Informe EDA completo sobre dataset de negocio real con detección de patrones y anomalías.

---

### SKILL 5: `machine-learning-business-analytics`
* **Fuente Oficial:** Talento Tech – Plan de Estudios 2026 (20 semanas / 16 clases). Documento: `docs/Talento_Tech_Machine_Learning.pdf`.
* **Contenido Temático (Cuatrimestre 4):**
  - Fundamentos del Aprendizaje Automático: Aprendizaje Supervisado vs No Supervisado vs Aprendizaje por Refuerzo.
  - Ciclo de vida de un proyecto de ML: Del problema de negocio a la inferencia.
  - Preprocesamiento Avanzado y Feature Engineering con **Scikit-Learn**:
    - Escalado y normalización (`StandardScaler`, `MinMaxScaler`).
    - Codificación de variables categóricas (`OneHotEncoder`, `OrdinalEncoder`).
    - Imputación avanzada (`SimpleImputer`, `KNNImputer`).
  - Modelos de Regresión: Regresión Lineal, Regresión Múltiple, Métricas de evaluación ($R^2$, RMSE, MAE).
  - Modelos de Clasificación: Regresión Logística, Árboles de Decisión, Random Forest. Métricas de evaluación (Matriz de confusión, Accuracy, Precision, Recall, F1-Score, Curva ROC-AUC).
  - Modelos No Supervisados: Clustering con **K-Means**, método del codo (Elbow Method) y Coeficiente de Silueta para segmentación de clientes/productos.
  - Validación y Optimización: Validación cruzada (`K-Fold`), ajuste de hiperparámetros con `GridSearchCV` y `RandomizedSearchCV`.
  - Construcción de Pipelines robustos (`Pipeline`, `ColumnTransformer`) para evitar Data Leakage.
  - Proyecto Integrador: Modelo predictivo de clasificación o regresión con entrega de informe y métricas de impacto comercial.

---

### SKILL 6: `powerbi-devops-fabric`
* **Fuente Oficial:** Formación Especializada por Vicente Antonio Juan Magallanes (Microsoft MVP en Power Platform, PL-300, DP-600, Fabric Analytics Engineer). Documento: `docs/Curso_PowerBI_DevOps_Vicente_Magallanes.jpg`.
* **Contenido Temático Profesional:**
  - Filosofía DevOps aplicada al ciclo de vida de Business Intelligence.
  - Formato Power BI Project (**PBIP**) y arquitectura de carpetas (`.SemanticModel` y `.Report`).
  - Control de versiones con **Git** adaptado a modelos de datos y reportes: Ramificación (Git Flow: `main`, `develop`, `feature/*`), Pull Requests, code review y resolución de conflictos de merge.
  - Integración de repositorios con **Azure DevOps Repos** y **GitHub**.
  - Automatización de despliegues con **Pipelines CI/CD** basados en ficheros YAML:
    - Creación y configuración de Azure Pipelines.
    - Configuración de Agentes Self-Hosted y Microsoft-Hosted.
    - Autenticación segura mediante Service Principals y App Registrations en **Microsoft Entra ID** (Azure AD).
  - Integración con **Microsoft Fabric**:
    - Conexión nativa de Workspaces de Fabric con Git.
    - Deployment Pipelines (Canalizaciones de implementación) de Fabric (Entornos DEV -> TEST -> PROD).
    - Despliegue automatizado de Modelos Semánticos y Reportes sin intervención manual.
  - Gestión de incidencias, trazabilidad completa y tableros en Azure Boards.

---

### SKILL 7: `dbt-bi-data-modeling`
* **Fuente Oficial:** Proyecto Empresarial Real Retail Analytics (dbt Core + Google BigQuery).
* **Contenido Temático:**
  - Modelado Dimensional Kimball para arquitecturas de Data Warehouse modernas: Tablas de Hechos (Fact Tables) y Tablas de Dimensiones (Dimension Tables: Tipo 1 y Tipo 2 SCD).
  - Estructuración de capas dbt: `staging` (fuentes sin procesar, casteos básicos), `intermediate` (reconciliaciones de negocio, agregaciones) y `marts` (modelos dimensionales listos para consumo).
  - Optimización y FinOps en **Google BigQuery**:
    - Estrategias de particionamiento por fecha de transacción (`partition by date`).
    - Estrategias de clustering por atributos de alta cardinalidad (`cluster by customer_id, store_id`).
    - Reducción de costos de consulta y tiempos de escaneo en queries de alta escala.
  - Aseguramiento de Calidad de Datos (dbt Tests):
    - Pruebas genéricas obligatorias (`unique`, `not_null`, `relationships` de integridad referencial, `accepted_values`).
    - Pruebas singulares de reconciliación contable: Validación de que `Venta Bruta - Descuentos - Devoluciones - Cancelaciones = Venta Neta`.
  - Documentación viva y linaje de datos con `dbt docs generate`.

---

### SKILL 8: `powerbi-developer-pbip`
* **Fuente Oficial:** Proyecto Empresarial Real Dashboard Ejecutivo Retail Analytics DAX + HTML + CSS.
* **Contenido Temático:**
  - Arquitectura PBIP de bajo nivel: Control manual de TMDL (`Tabular Model Definition Language`) y PBIR (`Power BI Report Format`).
  - Reglas críticas de compilación TMDL:
    - Codificación obligatoria **UTF-8 sin BOM**. Eliminación estricta del encabezado BOM (`0xEF, 0xBB, 0xBF`) para evitar el error fatal de Analysis Services.
    - Sintaxis de expresiones multilínea: Delimitación estricta con exactamente 3 comillas invertidas (```` ``` ````).
  - Arquitectura de Canvas y Grilla Ejecutiva 1920x1080: Alineación milimétrica por coordenadas (`x, y, width, height`), márgenes y gutters estructurados.
  - Diseño DAX Avanzado con Motor Gráfico HTML/CSS/SVG:
    - Creación de tarjetas KPI dinámicas con SVG nativo generado por DAX (sparklines, barras de progreso, variaciones porcentuales).
    - Efecto 3D Dual Flip interactivo: Animación de giro de 180° en CSS puro mediante `:hover` y persistencia al clic mediante checkbox oculto `:checked`.
    - Lógica de Storytelling y diagnóstico en el reverso de cada visual con narrativa ejecutiva automática en DAX.
  - Automatización y Diagnóstico en Vivo:
    - Conexión a la instancia local de Analysis Services de Power BI Desktop mediante puertos dinámicos (`msmdsrv.exe`).
    - Ejecución de queries DAX por consola mediante PowerShell / Python con ADOMD.NET / AMO.

---

### SKILL 9: `expert-data-analytics-visualization-ai`
* **Fuente Oficial:** Certificación Udemy – DataBoosters Academy (Instructores: Jorge Alberto Chávez Sarmiento, Juan Carlos Hernández Ramírez, Luis Alberto Reyes, Flavio César Sandoval Muñoz). Emitido: 13 de Noviembre de 2026. Duración: 47 horas totales (387 clases, 62 secciones). Certificado ID: `UC-9072cb6c-85db-4e8e-9505-6c9b5fe78d17`. Documento: `docs/Experto_En_Análisis_Y_Visualización_De_Datos.pdf`.
* **Contenido Temático (Las 7 Herramientas Líderes + Inteligencia Artificial Aplicada):**
  - **Proceso ETL Completo Pre-Visualización:** Limpieza y transformación de datos con funciones de texto, fecha, búsqueda y lógica condicional antes de su modelado visual.
  - **Excel Analítico Avanzado + IA:** Creación de dashboards con Tablas Dinámicas, KPIs, gráficos interactivos y uso de la herramienta *Analizar datos con IA integrada*.
  - **SQL / MySQL y Optimización de Rendimiento:** Consultas desde cero hasta avanzadas (`SELECT`, `JOINs`, subconsultas, `GROUP BY`, `HAVING`) y optimización de rendimiento mediante índices (`CREATE INDEX`), predicados *SARGable* y caché.
  - **Python (POO) + Asistencia con Claude AI:** Tipos de datos, estructuras, Programación Orientada a Objetos (POO), manejo de archivos (`File I/O`) y uso práctico de **Claude (IA)** para escribir, depurar y optimizar código Python aplicado al análisis de datos.
  - **Lenguaje R para Análisis Estadístico y Exploratorio:** Vectores, dataframes, programación funcional con la familia `apply` (`apply`, `lapply`, `sapply`, `tapply`), gráficos personalizados, histogramas, boxplots y EDA.
  - **Looker Studio (Data Studio):** Diseño de reportes con campos calculados, KPIs de marketing, combinación de fuentes (*Data Blending*), storytelling visual y publicación web.
  - **Power BI + Microsoft Copilot (IA):** Power Query, transformaciones, DAX, visualizaciones avanzadas, mapas geográficos, líneas de tendencia analíticas y uso de **Microsoft Copilot en Power BI** para crear reportes, generar medidas DAX y extraer insights con lenguaje natural.
  - **Tableau Public / Desktop:** Importación de datos, transformación de columnas, aplicación de filtros e interactividad, y construcción de dashboards con gráficos de barras, líneas y mapas interactivos.

---

### SKILL 10: `powerbi-enterprise-blueprints`
* **Fuente Oficial:** Suite Propia de Arquitectura Enterprise Power BI 2026, PBIP (TMDL/PBIR) & Microsoft Fabric desarrollada bajo el estándar v2.1 con arquitectura **Hub & Spoke** (1 skill maestra + 28 blueprints sectoriales bajo demanda). Documentación ejecutiva completa: `docs/Guia_Enterprise_PowerBI_2026_28_Rubros.pdf`.
* **Contenido Temático & Activos de Ingeniería:**
  - **Prompt Maestro Genérico v2.1 (`SKILL.md`):**
    - **Activación Modular por Alcance (Modos A / B / C):** Modo A (Power BI Desktop Local, omitiendo Fabric/CI-CD), Modo B (PBIP + Git Flow) y Modo C (Enterprise Microsoft Fabric con Direct Lake, Variable Libraries, `fabric-cicd` y Deployment Pipelines DEV → TEST → PROD).
    - **Selector de Identidad Visual & Ilustración Temática Opcional en Etapa 0:** 4 estilos seleccionables por proyecto (**A: Light IBCS**, **B: Dark Executive**, **C: Gradiente Azul Océano/Turquesa WCAG**, **D: Brand Custom**) + pregunta obligatoria sobre ilustración temática del rubro incrustada en una única imagen de fondo `1920×1080` sin afectar el rendimiento.
    - **Escala Tipográfica Mandatoria 1920×1080 (Piso Absoluto ≥ 11 pt):** Títulos de página 24–28 pt, KPI callout 32–42 pt, títulos de gráfico 15–17 pt, etiquetas/leyendas/slicers 12–13 pt y ejes ≥ 11 pt ("Óptimo a la Primera").
    - **Estándar DAX & Fabric 2026:** DAX User-Defined Functions (`FUNCTION`), Calendar-Based Time Intelligence (4-4-5 Retail, Fiscal, Semana Cine Jue–Mié), Calculation Groups, Field Parameters, Window Functions (`OFFSET`/`WINDOW`), New Card con Trend Charts, New List Slicer, Thin Reports y Prep Data for AI.
    - **Protocolo Anti-Amnesia (`PROJECT_STATE.md`) y Ejecución por Etapas 0 a 8:** Auditoría previa obligatoria (`STOP & WAIT`) antes de tocar archivos y validación secuencial con memoria persistente.
  - **Escudo Integral de 20 Errores Críticos Silenciosos (`references/20_escudos_errores_silenciosos.md`):** Blindaje en 4 capas (Origen/Power Query, VertiPaq/TMDL, DAX/Formula Engine y UX/Seguridad/Fabric) incluyendo transición de contexto en iteradores, `USERELATIONSHIP` + `CROSSFILTER`, `KEEPFILTERS`, explosión de matriz con `+ 0`, medidas semi-aditivas, `Sort By Column` + `REMOVEFILTERS`, `SUMMARIZE`, `DateTime` oculto, `Fixed Decimal`, `UTF-8 sin BOM`, Direct Lake fallback y precedencia de RLS/Calculation Groups.
  - **28 Blueprints Especializados por Industria (`references/rubros/01_*.md` a `28_*.md`):**
    - 01 Retail Omnicanal · 02 E-commerce & Growth · 03 Finanzas & FP&A · 04 RRHH & People Analytics · 05 Supply Chain & Logística · 06 Ventas B2B & CRM · 07 SaaS & Suscripciones · 08 Manufactura & OEE · 09 Salud & Hospitales · 10 Banca, Seguros & Fintech · 11 Proyectos & PMO · 12 Inmobiliaria & Real Estate · 13 IT, Ciberseguridad & Cloud FinOps · 14 Agroindustria (AgTech) · 15 Energía, Oil & Gas · 16 Telecomunicaciones · 17 Educación & EdTech · 18 Turismo, Hotelería & Gastronomía · 19 Marketing Digital & Paid Media · 20 Deportes & Sports Analytics · 21 Cine, Medios & Streaming (OTT) · 22 Contact Center & CX · 23 Transporte, Movilidad & Flotas · 24 ESG & Huella de Carbono · 25 Sector Público, Gobierno & ONG · 26 Legal, Compliance & GRC · 27 Industria Farmacéutica & Pharma · 28 Minería & Recursos Naturales.
  - **Kit de Activos Validados:**
    - 3 Temas JSON WCAG listos para importar (`examples/Theme_Light_IBCS_WCAG.json`, `Theme_Dark_Executive_WCAG.json`, `Theme_OceanBlue_Turquoise_WCAG.json`).
    - Script auditor automático de Etapa 7 (`scripts/audit_pbir_typography_and_tmdl.py`) que valida 0 archivos `.tmdl` con BOM y 0 propiedades `fontSize < 11` en JSON PBIR/Theme.

---

### SKILL 11: `powerbi-data-app-design-system`
* **Fuente Oficial:** Sistema Propio de Dirección de Arte & Ingeniería Visual **Data App** para Power BI PBIP (Estándar 2026), diseñado a partir de 11 referentes visuales ejecutivos/SaaS para lograr dashboards visualmente impactantes desde la primera ejecución ("Cero Retrabajo"). Integrada automáticamente con Skill 10 (`powerbi-enterprise-blueprints`).
* **Contenido Temático & Activos Ejecutables:**
  - **Protocolo Director de Arte Proactivo (`SKILL.md`):** La IA elige y justifica automáticamente el mejor de los **6 Arquetipos Data App**, la paleta WCAG 60–30–10 y los gráficos óptimos (100% Power BI Nativo + DAX SVG por defecto; `HTML Content`/`Deneb` opcional), entregando una vista previa `1920×1080` PNG en Etapa 0 para aprobación en 1 paso.
  - **6 Arquetipos Data App Oficiales (`references/6_arquetipos_data_app.md`):**
    1. `01_atlas_dark` (*ATLAS Dark SaaS* — operaciones, inventario, IT, SaaS)
    2. `02_tabsales_light` (*TABSALES Clean Light* — ventas, retail, e-commerce, CRM)
    3. `03_planning_ibcs_navy` (*PLANNING IBCS Navy* — finanzas, FP&A, presupuesto)
    4. `04_teal_sidebar` (*TEAL Executive Sidebar* — RRHH, salud, educación, dirección)
    5. `05_hero_split` (*HERO Split Temático* — logística, transporte, flotas, agro, turismo)
    6. `06_obsidian_telemetry` (*OBSIDIAN Telemetry* — ventas globales/GIS, energía, minería, SOC)
  - **Motor Generador de Chasis `1920×1080` + Coordenadas Sincronizadas (`scripts/generate_data_app_chassis.py`):** Genera fondos HD (`SVG ➔ PNG` vía Chrome/Edge headless o PyMuPDF) con **`--kpi-count` dinámico (`3..6`)** y exporta `layout_grid_<arquetipo>.json` con las coordenadas exactas `(x, y, width, height)` de cada slot visual.
  - **6 Temas Corporativos JSON WCAG 2.1 (`examples/themes/01_*.json` a `06_*.json`):** Contraste mínimo verificado entre `6.61:1` y `7.58:1`, piso tipográfico `>= 11 pt` y fondos transparentes sobre chasis.
  - **10 Plantillas *Golden Visuals* PBIR (`examples/pbir_visuals/` y `advanced/`):** *New Card*, barras ranking limpias sin eje redundante, área degradada, donut limpio, tabla Micro-SVG, *Button Slicer* en pills, **columnas comparativas IBCS**, **matriz Heatmap 2D**, **Small Multiples** y **barras apiladas 100%**.
  - **Árbol de Decisión por Cardinalidad, *Action Titles* DAX y Ordenamiento Inteligente (`references/chart_selection_and_antipatterns.md`):** Adapta automáticamente visuales a la cardinalidad real (`2–4` Donut, `5–10` Barras, `>10` Top N/Tabla SVG), profundidad temporal y ausencia de geografía.
  - **Biblioteca DAX Micro-SVG 100% Nativa (`references/dax_svg_components.md`):** Status Pills (`Active / On Time / At Risk`), avatares circulares, barras de progreso inline, delta badges, bullet charts IBCS, sparklines 12M y barras KPI estilo ATLAS (`DataCategory = ImageUrl`).
  - **Auditor Matemático Pre-Entrega (`scripts/audit_data_app_pbir.py`):** Valida automáticamente contraste WCAG 2.1 (`>= 4.5:1` / `>= 3.0:1`), colisiones geométricas PBIR, desbordes fuera de `1920×1080`, títulos genéricos prohibidos, fuentes `>= 11 pt`, TMDL UTF-8 sin BOM y genera radiografía visual PNG (`audit_wireframe.png`).




