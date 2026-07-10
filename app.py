# ==========================================================
# CALCULADORA PROFESIONAL DE TIR
# app.py - PARTE 1
# ==========================================================

import os

import streamlit as st
import pandas as pd

from estilos import cargar_estilos
from componentes import tarjeta

from funciones import (
    validar_datos,
    calcular_tir,
    dataframe_iteraciones,
    resumen_proyecto,
    curva_van,
    clasificar_tir
)

from graficos import (
    grafico_van,
    grafico_convergencia,
    grafico_error,
    grafico_flujos,
    grafico_estado,
    indicador_tir
)

from exportar import (
    generar_resumen,
    exportar_excel,
    exportar_pdf,
    exportar_csv
)


# ==========================================================
# CONFIGURACIÓN DE LA PÁGINA
# ==========================================================

st.set_page_config(
    page_title="Calculadora Profesional de TIR",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

cargar_estilos()


# ==========================================================
# ENCABEZADO
# ==========================================================

col_logo, col_titulo = st.columns([1, 5])

with col_logo:

    logo = "assets/logo.png"

    if os.path.exists(logo):
        st.image(logo, width=90)

with col_titulo:

    st.title("📈 Calculadora Profesional de TIR")

    st.caption(
        "Método de Newton-Raphson para el cálculo de la Tasa Interna de Retorno"
    )

st.divider()


# ==========================================================
# SIDEBAR
# ==========================================================

st.sidebar.header("⚙ Configuración del Proyecto")

inversion = st.sidebar.number_input(
    "Inversión Inicial",
    min_value=0.01,
    value=100000.00,
    step=1000.00,
    format="%.2f"
)

cantidad = st.sidebar.number_input(
    "Cantidad de Flujos",
    min_value=1,
    max_value=50,
    value=5,
    step=1
)

st.sidebar.markdown("---")
st.sidebar.subheader("💵 Flujos de Caja")

flujos = []

for i in range(int(cantidad)):

    flujo = st.sidebar.number_input(
        f"Flujo {i+1}",
        value=30000.00,
        step=1000.00,
        format="%.2f",
        key=f"flujo_{i}"
    )

    flujos.append(flujo)

st.sidebar.markdown("---")

tasa_inicial = st.sidebar.number_input(
    "Tasa Inicial",
    value=0.10,
    format="%.4f"
)

tolerancia = st.sidebar.number_input(
    "Tolerancia",
    value=0.000001,
    format="%.8f"
)

max_iteraciones = st.sidebar.number_input(
    "Máximo de Iteraciones",
    min_value=10,
    max_value=1000,
    value=100,
    step=10
)

st.sidebar.markdown("---")

calcular = st.sidebar.button(
    "🚀 Calcular TIR",
    use_container_width=True
)


# ==========================================================
# MENSAJE INICIAL
# ==========================================================

if not calcular:

    st.info(
        "Ingrese la información del proyecto en el panel izquierdo y presione **Calcular TIR**."
    )

    st.stop()


# ==========================================================
# VALIDACIÓN DE DATOS
# ==========================================================

valido, mensaje = validar_datos(
    inversion,
    flujos
)

if not valido:

    st.error(mensaje)

    st.stop()


# ==========================================================
# CÁLCULO DE LA TIR
# ==========================================================

try:

    resultado = calcular_tir(
        inversion=inversion,
        flujos=flujos,
        tasa_inicial=tasa_inicial,
        tolerancia=tolerancia,
        max_iteraciones=max_iteraciones
    )

except Exception as e:

    st.error(str(e))

    st.stop()


# ==========================================================
# PREPARACIÓN DE INFORMACIÓN
# ==========================================================

df_iteraciones = dataframe_iteraciones(resultado)

resumen = resumen_proyecto(
    inversion,
    flujos,
    resultado
)

estado = clasificar_tir(
    resultado["tir"]
)

tasas, vanes = curva_van(
    inversion,
    flujos
)

resumen_exportar = generar_resumen(
    inversion,
    flujos,
    resultado["tir"],
    len(resultado["iteraciones"])
)

excel = exportar_excel(
    resumen_exportar,
    df_iteraciones
)

pdf = exportar_pdf(
    resumen_exportar,
    df_iteraciones
)

csv = exportar_csv(
    df_iteraciones
)

# ==========================================================
# A PARTIR DE AQUÍ COMIENZA LA PARTE 2
# (Dashboard, KPIs, gráficos y exportaciones)
# ==========================================================
# ==========================================================
# DASHBOARD
# ==========================================================

st.markdown("## 📊 Resumen del Proyecto")

col1, col2, col3, col4 = st.columns(4)

with col1:

    tarjeta(
        "TIR",
        f"{resultado['tir']*100:.4f} %",
        "📈",
        "#10B981"
    )

with col2:

    tarjeta(
        "Estado",
        estado,
        "🎯",
        "#2563EB"
    )

with col3:

    tarjeta(
        "Iteraciones",
        str(len(resultado["iteraciones"])),
        "🔄",
        "#F59E0B"
    )

with col4:

    utilidad = resumen["Utilidad"]

    tarjeta(
        "Utilidad",
        f"S/ {utilidad:,.2f}",
        "💰",
        "#8B5CF6"
    )
st.markdown("---")


# ==========================================================
# KPI ADICIONALES
# ==========================================================

kpi1, kpi2, kpi3 = st.columns(3)

with kpi1:
    st.metric(
        "Inversión Inicial",
        f"S/ {inversion:,.2f}"
    )

with kpi2:
    st.metric(
        "Ingresos",
        f"S/ {sum(flujos):,.2f}"
    )

with kpi3:
    st.metric(
        "Cantidad de Flujos",
        len(flujos)
    )

st.markdown("---")


# ==========================================================
# GRÁFICOS PRINCIPALES
# ==========================================================

col1, col2 = st.columns(2)

with col1:

    st.plotly_chart(
        grafico_van(
            tasas,
            vanes,
            resultado["tir"]
        ),
        use_container_width=True
    )

with col2:

    st.plotly_chart(
        indicador_tir(
            resultado["tir"]
        ),
        use_container_width=True
    )

st.markdown("---")

# ==========================================================
# SEGUNDA FILA
# ==========================================================

col1, col2 = st.columns(2)

with col1:

    st.plotly_chart(
        grafico_convergencia(
            df_iteraciones
        ),
        use_container_width=True
    )

with col2:

    st.plotly_chart(
        grafico_estado(
            estado
        ),
        use_container_width=True
    )

st.markdown("---")

# ==========================================================
# FLUJOS DE CAJA
# ==========================================================

st.subheader("💵 Flujos de Caja")

st.plotly_chart(
    grafico_flujos(
        flujos
    ),
    use_container_width=True
)

st.markdown("---")

# ==========================================================
# ERROR
# ==========================================================

st.subheader("📉 Error del Método")

st.plotly_chart(
    grafico_error(
        df_iteraciones
    ),
    use_container_width=True
)

st.markdown("---")

# ==========================================================
# TABLA DE ITERACIONES
# ==========================================================

st.subheader("📋 Historial de Iteraciones")

st.dataframe(
    df_iteraciones,
    use_container_width=True,
    hide_index=True
)

st.markdown("---")

# ==========================================================
# RESUMEN DEL PROYECTO
# ==========================================================

st.subheader("📄 Resumen")

col1, col2 = st.columns(2)

with col1:

    st.write(f"**Inversión Inicial:** S/ {inversion:,.2f}")

    st.write(f"**Ingresos Totales:** S/ {sum(flujos):,.2f}")

    st.write(f"**Utilidad:** S/ {resumen['Utilidad']:,.2f}")

with col2:

    st.write(f"**TIR:** {resultado['tir']*100:.4f}%")

    st.write(f"**Estado:** {estado}")

    st.write(f"**Iteraciones:** {len(resultado['iteraciones'])}")

st.markdown("---")

# ==========================================================
# EXPORTAR
# ==========================================================

st.subheader("📤 Exportar Resultados")

c1, c2, c3 = st.columns(3)

with c1:

    st.download_button(
        "📊 Descargar Excel",
        excel,
        "Resultado_TIR.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True
    )

with c2:

    st.download_button(
        "📄 Descargar PDF",
        pdf,
        "Resultado_TIR.pdf",
        mime="application/pdf",
        use_container_width=True
    )

with c3:

    st.download_button(
        "📑 Descargar CSV",
        csv,
        "Resultado_TIR.csv",
        mime="text/csv",
        use_container_width=True
    )

st.markdown("---")

# ==========================================================
# FOOTER
# ==========================================================

st.markdown(
    """
    <div style='text-align:center;
                padding:20px;
                color:#94A3B8;
                font-size:14px;'>

        <b>Calculadora Profesional de TIR</b><br>

        Método de Newton-Raphson<br>

        Desarrollado con ❤️ usando Streamlit

    </div>
    """,
    unsafe_allow_html=True
)