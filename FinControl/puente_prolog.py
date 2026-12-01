
# FINCONTROL - Conexion entre Python y Prolog

import subprocess
from pathlib import Path
from math import isfinite

# Ubicacion del archivo de reglas
RUTA_REGLAS = Path(__file__).resolve().parent / "reglas.pl"

# Mensajes que mostrara FINCONTROL
MENSAJES = {
    "estable": "ESTABLE: Mantienes un margen de dinero disponible.",
    "advertencia": "ADVERTENCIA: Has utilizado al menos el 80% de tus ingresos.",
    "alerta": "ALERTA: Tus gastos superan tus ingresos.",
    "sin_datos": "SIN DATOS: Todavia no hay movimientos financieros.",
    "sin_ingresos": "SIN INGRESOS: Tienes gastos registrados sin ingresos."
}


def evaluar_con_prolog(ingresos, gastos):

    # Validamos las cantidades
    ingresos = float(ingresos)
    gastos = float(gastos)

    if not all(isfinite(x) and x >= 0 for x in (ingresos, gastos)):
        raise ValueError("Montos no validos")

    # Consulta que Python enviara a Prolog
    consulta = (
        f"once(situacion({ingresos},"
        f"{gastos}, Estado)),write(Estado)"
    )

    # Ejecutamos SWI-Prolog
    resultado = subprocess.run(
        [
            "swipl",
            "-q",
            "-s",
            str(RUTA_REGLAS),
            "-g",
            consulta,
            "-t",
            "halt"
        ],
        capture_output=True,
        text=True,
        timeout=10,
        check=True
    )

    # Recibimos el resultado de Prolog
    estado = resultado.stdout.strip()

    if estado not in MENSAJES:
        raise ValueError("Prolog devolvio un estado desconocido")

    return MENSAJES[estado]


# Prueba de conexion
if __name__ == "__main__":
    print(evaluar_con_prolog(3000, 1400))
