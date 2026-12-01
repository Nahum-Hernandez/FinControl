
import customtkinter as ctk
from datetime import date
from math import isfinite
from tkinter import messagebox

from base_datos import (
    crear_tablas,
    registrar_movimiento,
    obtener_movimientos,
    calcular_totales
)

from finanzas import calcular_porcentaje_gastado
from puente_prolog import evaluar_con_prolog


# Configuracion visual
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Fincontrol(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("FINCONTROL - Control de Gastos")
        self.geometry("1100x700")
        self.minsize(900, 600)

        crear_tablas()

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.crear_menu()

        self.contenido = ctk.CTkScrollableFrame(
            self,
            fg_color="#0f172a",
            corner_radius=0
        )
        self.contenido.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        self.mostrar_inicio()

    # =====================================
    # MENU LATERAL
    # =====================================

    def crear_menu(self):

        self.menu = ctk.CTkFrame(
            self,
            width=230,
            corner_radius=0,
            fg_color="#111c30"
        )
        self.menu.grid(
            row=0,
            column=0,
            sticky="nsew"
        )
        self.menu.grid_propagate(False)

        ctk.CTkLabel(
            self.menu,
            text="FINCONTROL",
            font=ctk.CTkFont(
                size=25,
                weight="bold"
            ),
            text_color="#60a5fa"
        ).pack(pady=(35, 5))

        ctk.CTkLabel(
            self.menu,
            text="Finanzas personales",
            text_color="#94a3b8"
        ).pack(pady=(0, 35))

        opciones = [
            ("Inicio", self.mostrar_inicio),
            ("Ingresos", self.mostrar_ingresos),
            ("Gastos", self.mostrar_gastos),
            ("Historial", self.mostrar_historial),
            ("Estadisticas", self.mostrar_estadisticas)
        ]

        for nombre, comando in opciones:

            ctk.CTkButton(
                self.menu,
                text=nombre,
                command=comando,
                height=45,
                anchor="w",
                fg_color="transparent",
                hover_color="#1e3a5f",
                font=ctk.CTkFont(size=15)
            ).pack(
                fill="x",
                padx=15,
                pady=5
            )

    # =====================================
    # FUNCIONES DE INTERFAZ
    # =====================================

    def limpiar_contenido(self):

        for widget in self.contenido.winfo_children():
            widget.destroy()

    def crear_titulo(self, texto):

        ctk.CTkLabel(
            self.contenido,
            text=texto,
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            )
        ).pack(
            anchor="w",
            padx=35,
            pady=(35, 20)
        )

    def crear_tarjeta(self, padre, titulo, monto, color):

        tarjeta = ctk.CTkFrame(
            padre,
            fg_color="#1e293b",
            corner_radius=15
        )

        tarjeta.pack(
            side="left",
            expand=True,
            fill="both",
            padx=10
        )

        ctk.CTkLabel(
            tarjeta,
            text=titulo,
            font=ctk.CTkFont(size=16),
            text_color="#94a3b8"
        ).pack(pady=(25, 10))

        ctk.CTkLabel(
            tarjeta,
            text=f"${monto:,.2f}",
            font=ctk.CTkFont(
                size=27,
                weight="bold"
            ),
            text_color=color
        ).pack(pady=(0, 25))

    # =====================================
    # PANEL PRINCIPAL
    # =====================================

    def mostrar_inicio(self):

        self.limpiar_contenido()
        self.crear_titulo("Panel Principal")

        ctk.CTkLabel(
            self.contenido,
            text="Resumen de tus finanzas personales",
            text_color="#94a3b8",
            font=ctk.CTkFont(size=15)
        ).pack(anchor="w", padx=35)

        totales = calcular_totales()

        tarjetas = ctk.CTkFrame(
            self.contenido,
            fg_color="transparent"
        )
        tarjetas.pack(
            fill="x",
            padx=25,
            pady=35
        )

        self.crear_tarjeta(
            tarjetas,
            "Ingresos Totales",
            totales["ingresos"],
            "#22c55e"
        )

        self.crear_tarjeta(
            tarjetas,
            "Gastos Totales",
            totales["gastos"],
            "#ef4444"
        )

        self.crear_tarjeta(
            tarjetas,
            "Saldo Disponible",
            totales["saldo"],
            "#60a5fa"
        )

        self.mostrar_analisis_financiero(
            totales["ingresos"],
            totales["gastos"]
        )

    # =====================================
    # PROGRAMACION LOGICA CON PROLOG
    # =====================================

    def mostrar_analisis_financiero(self, ingresos, gastos):

        # Programacion funcional con Python
        porcentaje = calcular_porcentaje_gastado(
            ingresos,
            gastos
        )

        # Programacion logica con Prolog
        try:
            situacion = evaluar_con_prolog(
                ingresos,
                gastos
            )
        except (
            FileNotFoundError,
            ValueError,
            subprocess_error(),
            TimeoutError
        ) as error:
            situacion = (
                "ERROR: No se pudo consultar Prolog. "
                f"{error}"
            )

        panel = ctk.CTkFrame(
            self.contenido,
            fg_color="#1e293b",
            corner_radius=15
        )

        panel.pack(
            fill="x",
            padx=35,
            pady=15
        )

        ctk.CTkLabel(
            panel,
            text="Analisis Financiero Inteligente",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            )
        ).pack(pady=(20, 10))

        ctk.CTkLabel(
            panel,
            text=f"Has utilizado el {porcentaje:.2f}% "
                 "de tus ingresos.",
            font=ctk.CTkFont(size=16)
        ).pack(pady=10)

        color = "#22c55e"

        if situacion.startswith(("ALERTA", "ERROR")):
            color = "#ef4444"

        elif situacion.startswith("ADVERTENCIA"):
            color = "#f59e0b"

        elif situacion.startswith("SIN"):
            color = "#94a3b8"

        barra = ctk.CTkProgressBar(
            panel,
            width=450,
            height=15,
            progress_color=color
        )
        barra.pack(pady=15, padx=25)
        barra.set(min(max(porcentaje / 100, 0), 1))

        ctk.CTkLabel(
            panel,
            text=situacion,
            text_color=color,
            font=ctk.CTkFont(size=15),
            wraplength=550
        ).pack(
            padx=20,
            pady=(10, 25)
        )

    # =====================================
    # FORMULARIOS
    # =====================================

    def crear_formulario(self, tipo):

        self.limpiar_contenido()
        self.crear_titulo(f"Registrar {tipo}")

        formulario = ctk.CTkFrame(
            self.contenido,
            fg_color="#1e293b",
            corner_radius=15
        )

        formulario.pack(
            fill="x",
            padx=35,
            pady=15
        )

        ctk.CTkLabel(
            formulario,
            text="Concepto"
        ).pack(
            anchor="w",
            padx=25,
            pady=(25, 5)
        )

        entrada_concepto = ctk.CTkEntry(
            formulario,
            placeholder_text="Ej. Beca o compra de comida",
            height=40
        )
        entrada_concepto.pack(
            fill="x",
            padx=25
        )

        ctk.CTkLabel(
            formulario,
            text="Categoria"
        ).pack(
            anchor="w",
            padx=25,
            pady=(20, 5)
        )

        if tipo == "Ingreso":
            categorias = [
                "Salario",
                "Beca",
                "Negocio",
                "Otros"
            ]
        else:
            categorias = [
                "Alimentacion",
                "Transporte",
                "Educacion",
                "Entretenimiento",
                "Salud",
                "Otros"
            ]

        selector_categoria = ctk.CTkOptionMenu(
            formulario,
            values=categorias,
            height=40
        )
        selector_categoria.pack(
            fill="x",
            padx=25
        )

        ctk.CTkLabel(
            formulario,
            text="Monto ($)"
        ).pack(
            anchor="w",
            padx=25,
            pady=(20, 5)
        )

        entrada_monto = ctk.CTkEntry(
            formulario,
            placeholder_text="0.00",
            height=40
        )
        entrada_monto.pack(
            fill="x",
            padx=25
        )

        mensaje = ctk.CTkLabel(
            formulario,
            text="",
            font=ctk.CTkFont(size=13)
        )
        mensaje.pack(pady=10)

        def guardar():

            concepto = entrada_concepto.get().strip()
            categoria = selector_categoria.get()
            monto_texto = entrada_monto.get().strip()

            if not concepto or not monto_texto:
                mensaje.configure(
                    text="Completa todos los campos.",
                    text_color="#ef4444"
                )
                return

            try:
                monto = float(monto_texto)

                if not isfinite(monto) or monto <= 0:
                    raise ValueError

                registrar_movimiento(
                    tipo,
                    concepto,
                    categoria,
                    monto,
                    date.today().isoformat()
                )

            except (ValueError, OverflowError):
                mensaje.configure(
                    text="Introduce un monto positivo valido.",
                    text_color="#ef4444"
                )
                return

            mensaje.configure(
                text="Movimiento registrado correctamente.",
                text_color="#22c55e"
            )

            entrada_concepto.delete(0, "end")
            entrada_monto.delete(0, "end")

        ctk.CTkButton(
            formulario,
            text=f"Guardar {tipo}",
            command=guardar,
            height=45
        ).pack(
            fill="x",
            padx=25,
            pady=(10, 25)
        )

    def mostrar_ingresos(self):
        self.crear_formulario("Ingreso")

    def mostrar_gastos(self):
        self.crear_formulario("Gasto")

    # =====================================
    # HISTORIAL
    # =====================================

    def mostrar_historial(self):

        self.limpiar_contenido()
        self.crear_titulo("Historial de Movimientos")

        movimientos = obtener_movimientos()

        if not movimientos:
            ctk.CTkLabel(
                self.contenido,
                text="No hay movimientos registrados."
            ).pack(pady=20)
            return

        for (
            id_mov,
            tipo,
            concepto,
            categoria,
            monto,
            fecha
        ) in movimientos:

            fila = ctk.CTkFrame(
                self.contenido,
                fg_color="#1e293b",
                corner_radius=10
            )

            fila.pack(
                fill="x",
                padx=35,
                pady=5
            )

            color = (
                "#22c55e"
                if tipo == "Ingreso"
                else "#ef4444"
            )

            signo = "+" if tipo == "Ingreso" else "-"

            ctk.CTkLabel(
                fila,
                text=(
                    f"{fecha} | {tipo} | "
                    f"{concepto} | {categoria}"
                ),
                anchor="w"
            ).pack(
                side="left",
                padx=15,
                pady=15
            )

            ctk.CTkLabel(
                fila,
                text=f"{signo}${monto:,.2f}",
                text_color=color,
                font=ctk.CTkFont(
                    size=15,
                    weight="bold"
                )
            ).pack(
                side="right",
                padx=15
            )

    # =====================================
    # ESTADISTICAS
    # =====================================

    def mostrar_estadisticas(self):

        self.limpiar_contenido()
        self.crear_titulo("Estadisticas Financieras")

        totales = calcular_totales()

        ctk.CTkLabel(
            self.contenido,
            text=f"Ingresos: ${totales['ingresos']:,.2f}",
            font=ctk.CTkFont(size=18),
            text_color="#22c55e"
        ).pack(pady=10)

        ctk.CTkLabel(
            self.contenido,
            text=f"Gastos: ${totales['gastos']:,.2f}",
            font=ctk.CTkFont(size=18),
            text_color="#ef4444"
        ).pack(pady=10)

        ctk.CTkLabel(
            self.contenido,
            text=f"Saldo: ${totales['saldo']:,.2f}",
            font=ctk.CTkFont(size=18)
        ).pack(pady=10)

        self.mostrar_analisis_financiero(
            totales["ingresos"],
            totales["gastos"]
        )


# Excepciones de comunicacion con Prolog
def subprocess_error():
    import subprocess
    return subprocess.SubprocessError


if __name__ == "__main__":
    app = Fincontrol()
    app.mainloop()
