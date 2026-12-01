
# FINCONTROL - PROGRAMACION FUNCIONAL

from functools import reduce
from math import isfinite


# =====================================
# FUNCIONES PURAS
# =====================================

# Calcula el dinero disponible
def calcular_saldo(ingresos, gastos):
    return ingresos - gastos


# REDUCE: suma los montos de una lista
def sumar_montos(montos):
    return reduce(
        lambda total, monto: total + monto,
        montos,
        0
    )


# FILTER: obtiene gastos mayores al limite
def filtrar_gastos_altos(gastos, limite):
    return list(
        filter(
            lambda gasto: gasto > limite,
            gastos
        )
    )


# MAP: calcula un porcentaje de cada monto
def aplicar_porcentajes(montos, porcentaje):
    return list(
        map(
            lambda monto: monto * porcentaje / 100,
            montos
        )
    )


# Calcula el porcentaje total gastado
def calcular_porcentaje_gastado(ingresos, gastos):

    if not all(isfinite(x) for x in (ingresos, gastos)):
        raise ValueError("Los montos deben ser finitos")

    # Evita dividir entre cero
    if ingresos <= 0:
        return 0

    return (gastos / ingresos) * 100


# =====================================
# ANALISIS DE MOVIMIENTOS
# =====================================

# Obtiene los montos de un tipo de movimiento
# Cada movimiento proviene de SQLite:
def obtener_montos_por_tipo(movimientos, tipo):

    filtrados = filter(
        lambda movimiento: movimiento[1] == tipo,
        movimientos
    )

    return list(
        map(
            lambda movimiento: movimiento[4],
            filtrados
        )
    )


# Calcula los ingresos, gastos y saldo
def resumen_financiero(movimientos):

    ingresos = sumar_montos(
        obtener_montos_por_tipo(movimientos, "Ingreso")
    )

    gastos = sumar_montos(
        obtener_montos_por_tipo(movimientos, "Gasto")
    )

    saldo = calcular_saldo(ingresos, gastos)

    porcentaje = calcular_porcentaje_gastado(
        ingresos,
        gastos
    )

    return {
        "ingresos": ingresos,
        "gastos": gastos,
        "saldo": saldo,
        "porcentaje": porcentaje
    }


# Identifica gastos mayores a una cantidad
def analizar_gastos_altos(movimientos, limite):

    gastos = obtener_montos_por_tipo(
        movimientos,
        "Gasto"
    )

    return filtrar_gastos_altos(gastos, limite)
