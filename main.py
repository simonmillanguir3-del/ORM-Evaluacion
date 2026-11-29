import argparse
import tkinter as tk
from tkinter import messagebox, ttk

from sqlalchemy.exc import SQLAlchemyError

from CRUD import ErrorPersistencia, ErrorValidacion
from CRUD.conexion import crear_motor
from datos_ejemplo import cargar_datos_ejemplo
from interfaz.arriendos import VistaArriendos
from interfaz.categorias import VistaCategorias
from interfaz.clientes import VistaClientes
from interfaz.equipos import VistaEquipos
from interfaz.estilos import aplicar_tema_azul
from interfaz.reportes import VistaReportes


def crear_pestanas(ventana, motor):
    pestanas = ttk.Notebook(ventana)
    categorias = VistaCategorias(pestanas, motor)
    pestanas.add(categorias, text="Categorías")
    equipos = VistaEquipos(pestanas, motor)
    pestanas.add(equipos, text="Equipos")
    clientes = VistaClientes(pestanas, motor)
    pestanas.add(clientes, text="Clientes")
    arriendos = VistaArriendos(pestanas, motor)
    pestanas.add(arriendos, text="Arriendos")
    reportes = VistaReportes(pestanas, motor)
    pestanas.add(reportes, text="Reportes")

    def actualizar_pestana(_evento):
        activa = pestanas.select()
        if activa == str(equipos):
            equipos.recargar()
        elif activa == str(arriendos):
            arriendos.recargar()

    pestanas.bind("<<NotebookTabChanged>>", actualizar_pestana)
    return pestanas, (categorias, equipos, clientes, arriendos, reportes)


def crear_ventana(motor, *, modo_demo=False):
    ventana = tk.Tk()
    ventana.title("Arriendo de equipamiento deportivo")
    ventana.geometry("1000x650")
    ventana.minsize(720, 500)
    aplicar_tema_azul(ventana)
    cabecera = ttk.Frame(ventana, style="Cabecera.TFrame", padding=(20, 12))
    cabecera.pack(fill="x", pady=(0, 12))
    cabecera.columnconfigure(0, weight=1)
    ttk.Label(cabecera, text="Gestión de arriendos deportivos",
              style="Titulo.TLabel").grid(row=0, column=0, sticky="w")
    estado = ttk.Label(cabecera, text="Modo presentación · Base temporal" if modo_demo else "Datos guardados",
                       style="Demo.TLabel")
    estado.grid(row=1, column=0, sticky="w", pady=(4, 0))

    pestanas, vistas = crear_pestanas(ventana, motor)
    margen = {"fill": "both", "expand": True, "padx": 20, "pady": (0, 20)}
    pestanas.pack(**margen)
    motor_demo = motor if modo_demo else None
    pestanas_demo = pestanas if modo_demo else None
    vistas_demo = vistas if modo_demo else ()

    def mostrar_demo(*, cargar=False):
        nonlocal motor_demo, pestanas_demo, vistas_demo
        motor_temporal = motor_demo
        try:
            if motor_temporal is None:
                motor_temporal = crear_motor(":memory:")
            if cargar:
                cargar_datos_ejemplo(motor_temporal)
        except (ErrorValidacion, ErrorPersistencia, SQLAlchemyError) as error:
            if motor_temporal is not None and motor_demo is None:
                motor_temporal.dispose()
            if isinstance(error, ErrorValidacion):
                messagebox.showwarning("Datos de ejemplo", str(error), parent=ventana)
            else:
                messagebox.showerror("Datos de ejemplo", "No se pudieron preparar los datos.", parent=ventana)
            return

        motor_demo = motor_temporal
        if pestanas_demo is None:
            pestanas_demo, vistas_demo = crear_pestanas(ventana, motor_demo)
            pestanas.pack_forget()
            pestanas_demo.pack(**margen)
        if not modo_demo:
            boton_modo.configure(text="Volver a mis datos", command=volver)
        if cargar:
            boton_demo.state(["disabled"])
            estado.configure(text="Modo presentación · Datos de ejemplo cargados")
            for vista in vistas_demo:
                vista.recargar()
        else:
            estado.configure(text="Modo presentación · Base temporal")

    def volver():
        nonlocal motor_demo, pestanas_demo, vistas_demo
        pestanas_demo.destroy()
        motor_demo.dispose()
        motor_demo, pestanas_demo, vistas_demo = None, None, ()
        pestanas.pack(**margen)
        estado.configure(text="Datos guardados")
        boton_demo.state(["!disabled"])
        boton_modo.configure(text="Presentación vacía", command=mostrar_demo)

    def cerrar_demo(evento):
        if evento.widget is ventana and motor_demo is not None and motor_demo is not motor:
            motor_demo.dispose()

    boton_demo = ttk.Button(cabecera, text="Cargar datos de ejemplo", style="Accion.TButton",
                           command=lambda: mostrar_demo(cargar=True))
    boton_demo.grid(row=0, column=1, padx=(12, 0), sticky="e")
    if not modo_demo:
        boton_modo = ttk.Button(cabecera, text="Presentación vacía", command=mostrar_demo)
        boton_modo.grid(row=1, column=1, pady=(4, 0), sticky="e")
        ventana.bind("<Destroy>", cerrar_demo)
    return ventana


def main(ruta_base=None, *, modo_demo=False):
    motor = crear_motor(":memory:" if modo_demo else ruta_base)
    try:
        crear_ventana(motor, modo_demo=modo_demo).mainloop()
    finally:
        motor.dispose()


if __name__ == "__main__":
    argumentos = argparse.ArgumentParser(description="Gestión de arriendos deportivos.")
    modos = argumentos.add_mutually_exclusive_group()
    modos.add_argument("--base", help="Ruta SQLite alternativa a arriendos.db.")
    modos.add_argument("--demo", action="store_true", help="Abre una presentación con una base temporal vacía.")
    opciones = argumentos.parse_args()
    main(opciones.base, modo_demo=opciones.demo)
