import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional
from cruds.crud_roles import buscar_roles, buscar_rol_por_nombre
from cruds.crud_departamentos import buscar_todos_los_departamentos, buscar_departamento
from classes.Usuarios import Usuario
from cruds.crud_empleado import buscar_empleado, editar_empleado
from utils.validar_contrasena import hashear_contrasena
from cruds.crud_proyectos import buscar_nombre_proyectos_asignados, buscar_proyecto_por_nombre
from cruds.crud_registro_tiempos import ingresar_registro_de_tiempo


class IngresoForm(tk.Toplevel):
    """Ventana emergente para crear o editar un Empleado."""

    def __init__(self, master, empleado_id: Optional[int] = None, callback=None):
        super().__init__(master)
        self.empleado_id = empleado_id
        self.callback = callback

        self.title_text = "Ingresar horas trabajadas"
        self.title(self.title_text)
        self.geometry("650x600")  # Aumentamos más el tamaño
        self.transient(master)
        self.grab_set()
        self.resizable(False, False)

        # Estilo para la ventana Toplevel
        style = ttk.Style()
        style.configure('TLabel', font=('Helvetica', 10))
        style.configure('TEntry', font=('Helvetica', 10))
        style.configure('TButton', font=('Helvetica', 10, 'bold'))
        style.configure('Accent.TButton', background='#48BB78', foreground='white')
        style.map('Accent.TButton', background=[('active', '#38A169')])

        self.crear_widgets()

    def crear_widgets(self):
        main_frame = ttk.Frame(self, padding="30")  # Más padding
        main_frame.pack(fill='both', expand=True)

        ttk.Label(main_frame, text=self.title_text, font=("Helvetica", 16, "bold"),
                  foreground='#2D3748').grid(row=0, column=0, columnspan=2, pady=(0, 25), sticky="w")

        # Configuración de la cuadrícula
        main_frame.grid_columnconfigure(0, weight=0)  # Etiqueta fija
        main_frame.grid_columnconfigure(1, weight=1)  # Entrada expandible

        campos = [
            ("Fecha (YYYY-MM-DD):", "fecha"),
            ("Cantidad de horas:", "horas"),
            ("Descripcion:", "descripcion")
        ]

        self.entries = {}
        row_num = 1
        for label_text, key in campos:

            ttk.Label(main_frame, text=label_text, width=30).grid(row=row_num, column=0, sticky="w", pady=7)  # Más pady

            entry = ttk.Entry(main_frame, width=50)  # Mayor ancho
            entry.grid(row=row_num, column=1, sticky="ew", pady=7)
            self.entries[key] = entry

            row_num += 1

        # Campos con Select (Combobox)
        ttk.Label(main_frame, text="Proyecto:", width=30).grid(row=row_num, column=0, sticky="w", pady=7)
        self.proyecto_var = tk.StringVar()
        try:
            data_proyectos = buscar_nombre_proyectos_asignados(self.empleado_id)
            if data_proyectos is None:
                messagebox.showinfo("Debes de tener un proyecto asignado, para ingresar tus horas.")
                self.callback()
            else:
                self.proyecto_combo = ttk.Combobox(main_frame, textvariable=self.proyecto_var,
                                                   values=data_proyectos,
                                                   state='readonly')
                self.proyecto_combo.grid(row=row_num, column=1, sticky="ew", pady=7)
                self.proyecto_combo.current(0)
                row_num += 1
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")
            self.callback()


        btn_guardar = ttk.Button(main_frame, text="Aceptar",
                                 command=self.guardar_ingreso, style='Accent.TButton')
        btn_guardar.grid(row=row_num, column=0, columnspan=2, pady=30, sticky="n")


    def guardar_ingreso(self):
        """Valida y simula el guardado de los datos."""
        data = {key: entry.get() for key, entry in self.entries.items()}
        nombre_proyecto = self.proyecto_var.get()
        print(nombre_proyecto)
        nombre_proyecto_limpio = nombre_proyecto.strip("{}")
        print(nombre_proyecto_limpio)

        try:
            datos_proyecto = buscar_proyecto_por_nombre(nombre_proyecto_limpio)
            print(datos_proyecto)
            ingresar_registro_de_tiempo(data['fecha'], data['horas'], data['descripcion'], self.empleado_id, datos_proyecto[0])
            messagebox.showinfo("Exito", "Horas ingresadas correctamente!")

        except Exception as e:
            messagebox.showerror("Error", f"No se pudo conectar a la base de datos. {e}")

        # Requisito: Validación de Entradas Seguras
        if not all([data['fecha'], data['horas']]):
            messagebox.showerror("Error de Validación",
                                 "Los campos Fecha y horas son obligatorios.")
            return



        if self.callback:
            self.callback()  # Refresca el listado en el Dashboard

        self.destroy()