"""
=========================================================
funciones.py
---------------------------------------------------------
Funciones matemáticas para el cálculo de la
Tasa Interna de Retorno (TIR)
Método: Newton-Raphson
=========================================================
"""

import numpy as np
import pandas as pd


# =========================================================
# VALIDACIONES
# =========================================================

def validar_datos(inversion, flujos):
    """
    Valida los datos ingresados.
    """

    if inversion <= 0:
        return False, "La inversión inicial debe ser mayor que cero."

    if len(flujos) == 0:
        return False, "Debe ingresar al menos un flujo."

    if all(f == 0 for f in flujos):
        return False, "Todos los flujos son cero."

    return True, ""


# =========================================================
# VAN
# =========================================================

def calcular_van(tasa, inversion, flujos):
    """
    Calcula el Valor Actual Neto.
    """

    van = -inversion

    for periodo, flujo in enumerate(flujos, start=1):
        van += flujo / ((1 + tasa) ** periodo)

    return van


# =========================================================
# DERIVADA DEL VAN
# =========================================================

def derivada_van(tasa, flujos):

    derivada = 0

    for periodo, flujo in enumerate(flujos, start=1):

        derivada -= (

            periodo * flujo

        ) / (

            (1 + tasa) ** (periodo + 1)

        )

    return derivada


# =========================================================
# NEWTON-RAPHSON
# =========================================================

def calcular_tir(
        inversion,
        flujos,
        tasa_inicial=0.10,
        tolerancia=1e-6,
        max_iteraciones=100
):

    historial = []

    tasa = tasa_inicial

    for i in range(max_iteraciones):

        van = calcular_van(
            tasa,
            inversion,
            flujos
        )

        derivada = derivada_van(
            tasa,
            flujos
        )

        if abs(derivada) < 1e-6:

            raise ZeroDivisionError(
                "La derivada es demasiado pequeña."
            )

        nueva_tasa = tasa - (van / derivada)

        error = abs(
            nueva_tasa - tasa
        )

        historial.append({

            "Iteración": i + 1,

            "Tasa": nueva_tasa,

            "VAN": van,

            "Derivada": derivada,

            "Error": error

        })

        if error < tolerancia:

            return {

                "tir": nueva_tasa,

                "iteraciones": historial,

                "convergio": True,

                "mensaje": "Convergencia alcanzada."

            }

        tasa = nueva_tasa

    return {

        "tir": tasa,

        "iteraciones": historial,

        "convergio": False,

        "mensaje": "No fue posible alcanzar la convergencia."

    }


# =========================================================
# DATAFRAME
# =========================================================

def dataframe_iteraciones(resultado):

    df = pd.DataFrame(
        resultado["iteraciones"]
    )

    df["Tasa"] = df["Tasa"] * 100

    return df


# =========================================================
# RESUMEN
# =========================================================

def resumen_proyecto(
        inversion,
        flujos,
        resultado
):

    ingresos = sum(flujos)

    utilidad = ingresos - inversion

    return {

        "Inversión": inversion,

        "Ingresos": ingresos,

        "Utilidad": utilidad,

        "TIR": resultado["tir"],

        "Iteraciones": len(
            resultado["iteraciones"]
        ),

        "Estado": (
            "Rentable"
            if resultado["tir"] > 0
            else "No rentable"
        )

    }


# =========================================================
# FORMATEO
# =========================================================

def formato_moneda(valor):

    return f"S/ {valor:,.2f}"


def formato_porcentaje(valor):

    return f"{valor*100:.4f} %"


# =========================================================
# CURVA VAN
# =========================================================

def curva_van(
        inversion,
        flujos,
        minimo=-0.40,
        maximo=1.00,
        puntos=250
):

    tasas = np.linspace(
        minimo,
        maximo,
        puntos
    )

    valores = []

    for tasa in tasas:

        if tasa <= -0.999:
            continue

        valores.append(
            calcular_van(
                tasa,
                inversion,
                flujos
            )
        )

    return tasas, valores


# =========================================================
# FLUJOS
# =========================================================

def obtener_flujos(
        inversion,
        flujos
):

    lista = [-inversion]

    lista.extend(flujos)

    return lista


# =========================================================
# SEMÁFORO
# =========================================================

def clasificar_tir(
        tir,
        tmar=None
):
    """
    Clasifica el proyecto.

    Si se especifica TMAR:
        compara TIR vs TMAR

    Si no:
        clasifica por rangos.
    """

    if tmar is not None:

        if tir > tmar:
            return "🟢 ACEPTADO"

        if abs(tir - tmar) < 0.005:
            return "🟡 EN EVALUACIÓN"

        return "🔴 RECHAZADO"

    # Clasificación simple
    if tir < 0:
        return "🔴 No rentable"

    if tir < 0.10:
        return "🟡 Baja rentabilidad"

    if tir < 0.20:
        return "🟢 Rentabilidad media"

    return "🚀 Alta rentabilidad"