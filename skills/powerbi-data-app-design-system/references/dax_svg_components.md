# Biblioteca Oficial de Componentes DAX Micro-SVG (100% Nativo Power BI)

> [!IMPORTANT]
> **REGLA DE IMPLEMENTACIÓN EN TMDL:**
> Toda medida DAX que devuelva un SVG **DEBE** configurarse en `.SemanticModel/definition/tables/_Medidas.tmdl` con:
> `dataCategory: ImageUrl`
> Y en el visual `tableEx` o `pivotTable` ajustar `imageHeight` / `imageWidth` según el `viewBox` del SVG (por defecto `28 px` de alto en filas de tabla, `40–50 px` para sparklines/tarjetas).
> **Cero visuales de terceros requeridos:** funciona 100% nativo en Power BI Desktop, Service y Fabric.

---

## 1. Status Pill (`Active / Inactive`, `On Time / At Risk`, `Óptimo / Alerta`)
*Replica los badges redondeados de TABSALES (Imágenes 3 y 4) con contraste WCAG garantizado.*

```dax
SVG_Status_Pill =
VAR _Estado = SELECTEDVALUE( Dim_Entidad[Estado], "Sin Dato" )
VAR _BgColor =
    SWITCH(
        _Estado,
        "Active", "#DCFCE7",
        "On Time", "#DCFCE7",
        "Óptimo", "#DCFCE7",
        "At Risk", "#FEE2E2",
        "Crítico", "#FEE2E2",
        "Delayed", "#FEF3C7",
        "#F1F5F9"
    )
VAR _TextColor =
    SWITCH(
        _Estado,
        "Active", "#166534",
        "On Time", "#166534",
        "Óptimo", "#166534",
        "At Risk", "#991B1B",
        "Crítico", "#991B1B",
        "Delayed", "#92400E",
        "#334155"
    )
VAR _DotColor =
    SWITCH(
        _Estado,
        "Active", "#16A34A",
        "On Time", "#16A34A",
        "At Risk", "#DC2626",
        "Delayed", "#D97706",
        "#64748B"
    )
RETURN
IF(
    NOT ISBLANK( _Estado ),
    "data:image/svg+xml;utf8," &
    "<svg xmlns='http://www.w3.org/2000/svg' width='104' height='26' viewBox='0 0 104 26'>" &
        "<rect x='1' y='1' width='102' height='24' rx='12' fill='" & _BgColor & "'/>" &
        "<circle cx='16' cy='13' r='3.5' fill='" & _DotColor & "'/>" &
        "<text x='56' y='17' text-anchor='middle' font-family='Segoe UI, sans-serif' font-size='11.5' font-weight='600' fill='" & _TextColor & "'>" & _Estado & "</text>" &
    "</svg>"
)
```

---

## 2. Avatar Circular con Iniciales + Nombre (`RB`, `TA`, `HL`)
*Replica el directorio de clientes/empleados tipo SaaS (Imagen 3).*

```dax
SVG_Avatar_Iniciales =
VAR _Nombre = SELECTEDVALUE( Dim_Cliente[Nombre_Completo] )
VAR _Iniciales =
    UPPER(
        LEFT( _Nombre, 1 ) &
        IF(
            CONTAINSSTRING( _Nombre, " " ),
            MID( _Nombre, FIND( " ", _Nombre ) + 1, 1 ),
            ""
        )
    )
RETURN
IF(
    NOT ISBLANK( _Nombre ),
    "data:image/svg+xml;utf8," &
    "<svg xmlns='http://www.w3.org/2000/svg' width='32' height='32' viewBox='0 0 32 32'>" &
        "<circle cx='16' cy='16' r='14.5' fill='#E0F2FE' stroke='#0284C7' stroke-width='1.2'/>" &
        "<text x='16' y='20.5' text-anchor='middle' font-family='Segoe UI, sans-serif' font-size='12' font-weight='700' fill='#0369A1'>" & _Iniciales & "</text>" &
    "</svg>"
)
```

---

## 3. Barra de Progreso / Datos Inline con Track de Fondo y Etiqueta
*Replica las tablas con barras limpias de TABSALES, PLANNING IBCS y OBSIDIAN (Imágenes 2, 6, 9 y 11).*

```dax
SVG_Barra_Inline =
VAR _Valor = [Venta Neta]
VAR _MaxVal =
    CALCULATE(
        MAXX( ALLSELECTED( Dim_Producto[Categoria] ), [Venta Neta] )
    )
VAR _Pct = MIN( 1, MAX( 0, DIVIDE( _Valor, _MaxVal, 0 ) ) )
VAR _AnchoMax = 110
VAR _AnchoBarra = ROUND( _Pct * _AnchoMax, 1 )
VAR _Etiqueta = FORMAT( _Valor, "$#,##0,.0K" )
VAR _ColorBarra = "#0D9488"   // Adaptar al color primario del Arquetipo activo
VAR _ColorTrack = "#E2E8F0"   // En Dark Mode usar "#1E293B"
VAR _ColorTexto = "#0F172A"   // En Dark Mode usar "#F8FAFC"
RETURN
IF(
    NOT ISBLANK( _Valor ),
    "data:image/svg+xml;utf8," &
    "<svg xmlns='http://www.w3.org/2000/svg' width='185' height='24' viewBox='0 0 185 24'>" &
        "<rect x='0' y='6' width='" & _AnchoMax & "' height='12' rx='4' fill='" & _ColorTrack & "'/>" &
        "<rect x='0' y='6' width='" & _AnchoBarra & "' height='12' rx='4' fill='" & _ColorBarra & "'/>" &
        "<text x='118' y='16' font-family='Segoe UI, sans-serif' font-size='11.5' font-weight='600' fill='" & _ColorTexto & "'>" & _Etiqueta & "</text>" &
    "</svg>"
)
```

---

## 4. Badge de Movimiento / Delta con Flecha (`↑ +12.4%` / `↓ -3.2%`)
*Replica las flechas de movimientos recientes de ATLAS (Imagen 1) y deltas de TABSALES (Imagen 2).*

```dax
SVG_Delta_Badge =
VAR _Delta = [Var YoY %]
VAR _EsPositivo = _Delta >= 0
VAR _Bg = IF( _EsPositivo, "#DCFCE7", "#FEE2E2" )      // Dark Mode: "#052E16" / "#450A0A"
VAR _Fg = IF( _EsPositivo, "#166534", "#991B1B" )      // Dark Mode: "#4ADE80" / "#F87171"
VAR _Icono = IF( _EsPositivo, "▲ ", "▼ " )
VAR _Texto = _Icono & FORMAT( _Delta, "+0.0%;-0.0%;0.0%" )
RETURN
IF(
    NOT ISBLANK( _Delta ),
    "data:image/svg+xml;utf8," &
    "<svg xmlns='http://www.w3.org/2000/svg' width='88' height='24' viewBox='0 0 88 24'>" &
        "<rect x='1' y='1' width='86' height='22' rx='11' fill='" & _Bg & "'/>" &
        "<text x='44' y='15.5' text-anchor='middle' font-family='Segoe UI, sans-serif' font-size='11' font-weight='700' fill='" & _Fg & "'>" & _Texto & "</text>" &
    "</svg>"
)
```

---

## 5. Bullet Chart IBCS (Real vs Meta / Presupuesto)
*Replica la comparación de cumplimiento dentro de tablas ejecutivas (Imagen 6).*

```dax
SVG_Bullet_Meta =
VAR _Actual = [Venta Neta]
VAR _Meta = [Presupuesto]
VAR _MaxEscala = MAX( _Actual, _Meta ) * 1.15
VAR _AnchoMax = 120
VAR _WActual = ROUND( DIVIDE( _Actual, _MaxEscala, 0 ) * _AnchoMax, 1 )
VAR _XMeta = ROUND( DIVIDE( _Meta, _MaxEscala, 0 ) * _AnchoMax, 1 )
VAR _Cumple = _Actual >= _Meta
VAR _ColorBar = IF( _Cumple, "#0D9488", "#E11D48" )
VAR _PctTexto = FORMAT( DIVIDE( _Actual, _Meta ), "0.0%" )
RETURN
IF(
    NOT ISBLANK( _Actual ) && NOT ISBLANK( _Meta ),
    "data:image/svg+xml;utf8," &
    "<svg xmlns='http://www.w3.org/2000/svg' width='180' height='24' viewBox='0 0 180 24'>" &
        "<rect x='0' y='7' width='" & _AnchoMax & "' height='10' rx='3' fill='#E2E8F0'/>" &
        "<rect x='0' y='7' width='" & _WActual & "' height='10' rx='3' fill='" & _ColorBar & "'/>" &
        "<line x1='" & _XMeta & "' y1='3' x2='" & _XMeta & "' y2='21' stroke='#0F172A' stroke-width='2.2'/>" &
        "<text x='128' y='16' font-family='Segoe UI, sans-serif' font-size='11.5' font-weight='700' fill='#0F172A'>" & _PctTexto & "</text>" &
    "</svg>"
)
```

---

## 6. Mini Sparkline de 12 Meses con Punto Final Destacado
*Replica los sparklines en tarjetas KPI y tablas (Imágenes 2 y 11).*

```dax
SVG_Sparkline_12M =
VAR _FechaMax = MAX( Dim_Calendario[Fecha] )
VAR _TablaMeses =
    FILTER(
        ALL( Dim_Calendario[AnioMes_Num] ),
        Dim_Calendario[AnioMes_Num] <= YEAR( _FechaMax ) * 100 + MONTH( _FechaMax )
            && Dim_Calendario[AnioMes_Num] > ( YEAR( _FechaMax ) - 1 ) * 100 + MONTH( _FechaMax )
    )
VAR _ConValores =
    ADDCOLUMNS(
        _TablaMeses,
        "@Val", [Venta Neta],
        "@Idx", RANKX( _TablaMeses, Dim_Calendario[AnioMes_Num], , ASC, DENSE )
    )
VAR _MinV = MINX( _ConValores, [@Val] )
VAR _MaxV = MAXX( _ConValores, [@Val] )
VAR _Rango = IF( _MaxV = _MinV, 1, _MaxV - _MinV )
VAR _Count = COUNTROWS( _ConValores )
VAR _Puntos =
    CONCATENATEX(
        _ConValores,
        VAR _X = ROUND( DIVIDE( [@Idx] - 1, MAX( 1, _Count - 1 ) ) * 124 + 4, 1 )
        VAR _Y = ROUND( 30 - ( DIVIDE( [@Val] - _MinV, _Rango ) * 24 ), 1 )
        RETURN _X & "," & _Y,
        " ",
        [@Idx], ASC
    )
VAR _UltX = 128
VAR _UltVal = MAXX( FILTER( _ConValores, [@Idx] = _Count ), [@Val] )
VAR _UltY = ROUND( 30 - ( DIVIDE( _UltVal - _MinV, _Rango ) * 24 ), 1 )
RETURN
IF(
    _Count >= 2,
    "data:image/svg+xml;utf8," &
    "<svg xmlns='http://www.w3.org/2000/svg' width='136' height='36' viewBox='0 0 136 36'>" &
        "<polyline fill='none' stroke='#0D9488' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round' points='" & _Puntos & "'/>" &
        "<circle cx='" & _UltX & "' cy='" & _UltY & "' r='3.2' fill='#0F766E'/>" &
    "</svg>"
)
```

---

## 7. Barra de Acento Inferior KPI estilo ATLAS (para New Card / Image)
*Replica el detalle visual inferior de las 4 tarjetas KPI de ATLAS Dark SaaS (Imagen 1).*

```dax
SVG_ATLAS_Progress_Bar =
VAR _Cumplimiento = MIN( 1, MAX( 0, [Cumplimiento Meta %] ) )
VAR _Ancho = ROUND( _Cumplimiento * 280, 0 )
VAR _Color =
    SWITCH(
        TRUE(),
        _Cumplimiento >= 0.95, "#22C55E",
        _Cumplimiento >= 0.80, "#3B82F6",
        "#F59E0B"
    )
RETURN
"data:image/svg+xml;utf8," &
"<svg xmlns='http://www.w3.org/2000/svg' width='280' height='6' viewBox='0 0 280 6'>" &
    "<rect x='0' y='0' width='280' height='6' rx='3' fill='#1E293B'/>" &
    "<rect x='0' y='0' width='" & _Ancho & "' height='6' rx='3' fill='" & _Color & "'/>" &
"</svg>"
```

---

## 8. Reglas Críticas para evitar fallos de SVG en Power BI
1. **Nunca uses `#` sin cuidado en URLs si se codifica como URI:** en `data:image/svg+xml;utf8,` Power BI Desktop / Service acepta `#RRGGBB` en SVG moderno, pero si notas algún color negro en un navegador corporativo antiguo, reemplaza `#` por `%23` (ej. `%230D9488`).
2. **Siempre define `width`, `height` y `viewBox` explícitos** para que Power BI no recorte ni deforme el componente.
3. **Usa `font-family='Segoe UI, sans-serif'`** para mantener consistencia tipográfica perfecta con el `Theme.json` de Power BI.
4. **Respeta el contraste WCAG 2.1** dentro de cada SVG (texto `#166534` sobre `#DCFCE7` = `7.1:1`; `#991B1B` sobre `#FEE2E2` = `6.5:1`; `#4ADE80` sobre `#052E16` = `9.8:1`).
