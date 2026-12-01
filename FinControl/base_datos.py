
import sqlite3
from pathlib import Path

# La base de datos estara en la carpeta del proyecto
RUTA_DB = Path(__file__).resolve().parent / "fincontrol.db"


def conectar():
    """Crear una conexion a SQLite."""
    return sqlite3.connect(RUTA_DB)


def crear_tablas():
    """Crear la tabla de movimientos si no existe."""

    with conectar() as conexion:
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS movimientos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tipo TEXT NOT NULL
                    CHECK(tipo IN ('Ingreso', 'Gasto')),
                concepto TEXT NOT NULL,
                categoria TEXT NOT NULL,
                monto REAL NOT NULL CHECK(monto > 0),
                fecha TEXT NOT NULL
            )
        """)


def registrar_movimiento(tipo, concepto, categoria, monto, fecha):
    """Guardar un ingreso o gasto."""

    if tipo not in ("Ingreso", "Gasto"):
        raise ValueError("Tipo de movimiento no valido")

    if not concepto.strip() or not categoria.strip():
        raise ValueError("Completa los campos obligatorios")

    monto = float(monto)

    if monto <= 0:
        raise ValueError("El monto debe ser mayor que cero")

    with conectar() as conexion:
        cursor = conexion.execute("""
            INSERT INTO movimientos
            (tipo, concepto, categoria, monto, fecha)
            VALUES (?, ?, ?, ?, ?)
        """, (tipo, concepto.strip(), categoria.strip(), monto, fecha))

        return cursor.lastrowid


def obtener_movimientos():
    """Consultar todos los movimientos registrados."""

    with conectar() as conexion:
        cursor = conexion.execute("""
            SELECT id, tipo, concepto, categoria, monto, fecha
            FROM movimientos
            ORDER BY fecha DESC, id DESC
        """)

        return cursor.fetchall()


def calcular_totales():
    """Consultar ingresos, gastos y saldo."""

    with conectar() as conexion:
        cursor = conexion.execute("""
            SELECT
                COALESCE(
                    SUM(CASE WHEN tipo = 'Ingreso'
                        THEN monto ELSE 0 END), 0
                ),
                COALESCE(
                    SUM(CASE WHEN tipo = 'Gasto'
                        THEN monto ELSE 0 END), 0
                )
            FROM movimientos
        """)

        ingresos, gastos = cursor.fetchone()

    return {
        "ingresos": ingresos,
        "gastos": gastos,
        "saldo": ingresos - gastos
    }


# Ejecutar la inicializacion al abrir directamente el archivo
if __name__ == "__main__":
    crear_tablas()
    print("Base de datos FINCONTROL creada correctamente.")
