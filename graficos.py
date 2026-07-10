"""
=========================================================
graficos.py
---------------------------------------------------------
Gráficos interactivos para la Calculadora Profesional
de TIR utilizando Plotly.
=========================================================
"""

import plotly.graph_objects as go
import plotly.express as px


# ==========================================================
# TEMA GENERAL
# ==========================================================

def aplicar_tema(fig, titulo):

    fig.update_layout(

        # title={
        #     "text": titulo,
        #     "x": 0.5,
        #     "font": {
        #         "size": 22,
        #         "color": "white"
        #     }
        # }
         title=dict(

        text=titulo,

        x=0.5,

        xanchor="center",

        y=0.96,

        yanchor="top",

        font=dict(
            size=24
        )

        ),

        template="plotly_dark",

        paper_bgcolor="#111827",

        plot_bgcolor="#111827",

        font=dict(
            family="Poppins",
            size=13,
            color="white"
        ),

        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        ),

        hovermode="x unified",

        legend=dict(
            bgcolor="rgba(0,0,0,0)"
        )
    )

    return fig


# ==========================================================
# VAN vs TASA
# ==========================================================

def grafico_van(tasas, vanes, tir=None):

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=[t * 100 for t in tasas],

            y=vanes,

            mode="lines",

            line=dict(
                color="#3B82F6",
                width=4
            ),

            name="VAN"

        )

    )

    fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="white"
    )

    if tir is not None:

        fig.add_vline(

            x=tir * 100,

            line_dash="dot",

            line_color="#10B981",

            annotation_text=f"TIR {tir*100:.2f}%"

        )

    fig.update_xaxes(
        title="Tasa (%)"
    )

    fig.update_yaxes(
        title="Valor Actual Neto"
    )

    return aplicar_tema(
        fig,
        "VAN vs Tasa de Descuento"
    )


# ==========================================================
# CONVERGENCIA
# ==========================================================

def grafico_convergencia(df):

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=df["Iteración"],

            y=df["Tasa"],

            mode="lines+markers",

            marker=dict(

                size=10,

                color="#10B981"

            ),

            line=dict(
                width=3
            ),

            name="TIR"

        )

    )

    fig.update_xaxes(
        title="Iteración"
    )

    fig.update_yaxes(
        title="Tasa (%)"
    )

    return aplicar_tema(
        fig,
        "Convergencia del Método Newton-Raphson"
    )


# ==========================================================
# ERROR
# ==========================================================

def grafico_error(df):

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=df["Iteración"],

            y=df["Error"],

            mode="lines+markers",

            line=dict(
                color="#F59E0B",
                width=3
            ),

            marker=dict(
                size=8
            ),

            name="Error"

        )

    )

    fig.update_yaxes(
        type="log",
        title="Error (Escala Log)"
    )

    fig.update_xaxes(
        title="Iteración"
    )

    return aplicar_tema(
        fig,
        "Convergencia del Error"
    )


# ==========================================================
# FLUJOS DE CAJA
# ==========================================================

def grafico_flujos(flujos):

    periodos = [f"P{i}" for i in range(1, len(flujos)+1)]

    colores = []

    for flujo in flujos:

        if flujo >= 0:
            colores.append("#2563EB")
        else:
            colores.append("#EF4444")

    fig = go.Figure()

    fig.add_trace(

        go.Bar(

            x=periodos,

            y=flujos,

            marker_color=colores,

            text=[f"S/ {x:,.2f}" for x in flujos],

            textposition="outside"

        )

    )

    fig.update_xaxes(
        title="Periodo"
    )

    fig.update_yaxes(
        title="Flujo"
    )

    return aplicar_tema(
        fig,
        "Flujos de Caja"
    )


# ==========================================================
# DONUT DE RENTABILIDAD
# ==========================================================

def grafico_estado(estado):

    if "ACEPTADO" in estado or "Rentable" in estado:

        valor = 100
        color = "#10B981"

    elif "EVALUACIÓN" in estado:

        valor = 60
        color = "#F59E0B"

    else:

        valor = 20
        color = "#EF4444"

    fig = go.Figure(

        go.Pie(

            values=[valor,100-valor],

            labels=["Estado",""],

            hole=0.75,

            marker_colors=[
                color,
                "#374151"
            ],

            textinfo="none"

        )

    )

    fig.update_layout(

        annotations=[

            dict(

                text=estado,

                x=0.5,

                y=0.5,

                showarrow=False,

                font=dict(

                    size=18,

                    color="white"

                )

            )

        ]

    )

    return aplicar_tema(
        fig,
        "Estado del Proyecto"
    )


# ==========================================================
# HISTOGRAMA DE FLUJOS
# ==========================================================

def histograma_flujos(flujos):

    fig = px.histogram(

        x=flujos,

        nbins=len(flujos),

        title="Distribución de Flujos"

    )

    return aplicar_tema(
        fig,
        "Distribución de Flujos"
    )


# ==========================================================
# DASHBOARD RESUMEN
# ==========================================================

def indicador_tir(tir):

    color = "#10B981"

    if tir < 0:
        color = "#EF4444"

    elif tir < 0.10:
        color = "#F59E0B"

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=tir*100,

            number={

                "suffix":" %"

            },

            gauge={

                "axis":{

                    "range":[0,100]

                },

                "bar":{

                    "color":color

                }

            }

        )

    )

    return aplicar_tema(
        fig,
        "Indicador de TIR"
    )