"""
=========================================================
exportar.py
---------------------------------------------------------
Módulo para exportar resultados de la Calculadora TIR
=========================================================
"""

from io import BytesIO
from datetime import datetime

import pandas as pd

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer,
)
from reportlab.lib.units import cm
from openpyxl.utils import get_column_letter

# ==========================================================
# EXPORTAR EXCEL
# ==========================================================

def exportar_excel(resumen, dataframe):

    wb = Workbook()
    ws = wb.active
    ws.title = "Resultado"

    azul = PatternFill("solid", fgColor="1E40AF")
    gris = PatternFill("solid", fgColor="E5E7EB")

    titulo = Font(
        bold=True,
        size=16,
        color="FFFFFF"
    )

    cabecera = Font(
        bold=True,
        color="FFFFFF"
    )

    borde = Border(

        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin")

    )

    ws["A1"] = "CALCULADORA PROFESIONAL DE TIR"

    ws["A1"].font = titulo
    ws["A1"].fill = azul

    ws.merge_cells("A1:B1")

    fila = 3

    for clave, valor in resumen.items():

        ws.cell(fila, 1).value = clave
        ws.cell(fila, 2).value = valor

        ws.cell(fila,1).fill = azul
        ws.cell(fila,2).fill = gris

        ws.cell(fila,1).font = cabecera

        ws.cell(fila,1).border = borde
        ws.cell(fila,2).border = borde

        fila += 1

    fila += 2

    for c, columna in enumerate(dataframe.columns, start=1):

        celda = ws.cell(fila, c)

        celda.value = columna

        celda.font = cabecera

        celda.fill = azul

        celda.alignment = Alignment(horizontal="center")

    fila += 1

    for registro in dataframe.itertuples(index=False):

        for c, valor in enumerate(registro, start=1):

            ws.cell(fila, c).value = valor

            ws.cell(fila, c).border = borde

        fila += 1

    for i, columna in enumerate(ws.columns, start=1):

        longitud = 0

        for celda in columna:

            try:
                if celda.value is not None:
                    longitud = max(longitud, len(str(celda.value)))
            except:
                pass

        ws.column_dimensions[get_column_letter(i)].width = longitud + 3

    salida = BytesIO()

    wb.save(salida)

    salida.seek(0)

    return salida


# ==========================================================
# EXPORTAR CSV
# ==========================================================

def exportar_csv(dataframe):

    return dataframe.to_csv(
        index=False
    ).encode("utf-8")


# ==========================================================
# EXPORTAR JSON
# ==========================================================

def exportar_json(dataframe):

    return dataframe.to_json(
        orient="records",
        indent=4
    )


# ==========================================================
# EXPORTAR PDF
# ==========================================================

def exportar_pdf(resumen, dataframe):

    salida = BytesIO()

    documento = SimpleDocTemplate(
        salida
    )

    estilos = getSampleStyleSheet()

    elementos = []

    elementos.append(

        Paragraph(
            "<b>CALCULADORA PROFESIONAL DE TIR</b>",
            estilos["Title"]
        )

    )

    elementos.append(

        Paragraph(

            datetime.now().strftime(
                "Fecha: %d/%m/%Y %H:%M"
            ),

            estilos["Normal"]

        )

    )

    elementos.append(
        Spacer(1, 0.4 * cm)
    )

    datos = [["Concepto", "Valor"]]

    for k, v in resumen.items():

        datos.append([k, str(v)])

    tabla = Table(datos)

    tabla.setStyle(

        TableStyle([

            ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#1E40AF")),

            ("TEXTCOLOR",(0,0),(-1,0),colors.white),

            ("GRID",(0,0),(-1,-1),0.5,colors.grey),

            ("ALIGN",(0,0),(-1,-1),"CENTER"),

            ("BACKGROUND",(0,1),(-1,-1),colors.beige),

            ("BOTTOMPADDING",(0,0),(-1,0),10)

        ])

    )

    elementos.append(tabla)

    elementos.append(
        Spacer(1,0.6*cm)
    )

    datos2 = [list(dataframe.columns)]

    datos2.extend(
        dataframe.values.tolist()
    )

    tabla2 = Table(datos2)

    tabla2.setStyle(

        TableStyle([

            ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#2563EB")),

            ("TEXTCOLOR",(0,0),(-1,0),colors.white),

            ("GRID",(0,0),(-1,-1),0.25,colors.black),

            ("ALIGN",(0,0),(-1,-1),"CENTER")

        ])

    )

    elementos.append(tabla2)

    documento.build(elementos)

    salida.seek(0)

    return salida


# ==========================================================
# RESUMEN
# ==========================================================

def generar_resumen(
        inversion,
        flujos,
        tir,
        iteraciones
):

    ingresos = sum(flujos)

    utilidad = ingresos - inversion

    return {

        "Fecha": datetime.now().strftime("%d/%m/%Y"),

        "Inversión": f"S/ {inversion:,.2f}",

        "Ingresos": f"S/ {ingresos:,.2f}",

        "Utilidad": f"S/ {utilidad:,.2f}",

        "TIR": f"{tir*100:.4f}%",

        "Iteraciones": iteraciones

    }