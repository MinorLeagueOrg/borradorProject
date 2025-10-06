import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional
from cruds.crud_proyectos import buscar_proyecto
from classes.Proyectos import Proyectos


class ProyectoForm(tk.Toplevel):
    """Ventana emergente para crear o editar un Proyecto."""

    def __init__(self, master, proyecto_id: Optional[int] = None, callback=None):
        super().__init__(master)
        self.entries = None
        self.master = master
        self.proyecto_id = proyecto_id
        self.callback = callback

        self.title_text = "Crear Nuevo Proyecto" if proyecto_id is None else f"Editar Proyecto ID: {proyecto_id}"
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

        if self.proyecto_id is not None:
            self.cargar_datos_simulados(self.proyecto_id)

    def crear_widgets(self):
        main_frame = ttk.Frame(self, padding="30")  # Más padding
        main_frame.pack(fill='both', expand=True)

        ttk.Label(main_frame, text=self.title_text, font=("Helvetica", 16, "bold"),
                  foreground='#2D3748').grid(row=0, column=0, columnspan=2, pady=(0, 25), sticky="w")

        # Configuración de la cuadrícula
        main_frame.grid_columnconfigure(0, weight=0)  # Etiqueta fija
        main_frame.grid_columnconfigure(1, weight=1)  # Entrada expandible

        campos = [
            ("Nombre del proyecto:", "nombre"),
            ("Descripcion:", "descripcion"),
            ("Fecha de Inicio (YYYY-MM-DD):", "fecha_de_inicio")
        ]
        self.entries = {}
        row_num = 1
        for label_text, key in campos:

            ttk.Label(main_frame, text=label_text, width=30).grid(row=row_num, column=0, sticky="w", pady=7)  # Más pady

            entry = ttk.Entry(main_frame, width=50)  # Mayor ancho
            entry.grid(row=row_num, column=1, sticky="ew", pady=7)
            self.entries[key] = entry

            row_num += 1


        # Botón Guardar (con estilo Accent)
        btn_guardar = ttk.Button(main_frame, text="Guardar Cambios" if self.proyecto_id else "Crear Proyecto",
                                 command=self.guardar_editar_proyecto, style='Accent.TButton')
        btn_guardar.grid(row=row_num, column=0, columnspan=2, pady=30, sticky="n")

    def cargar_datos_simulados(self, proyecto_id: int):
        print(f"Cargando datos del proyecto ID {proyecto_id}...")

        datos_proyecto = buscar_proyecto(proyecto_id)
        if datos_proyecto:
            datos_obj = {
                "nombre" : datos_proyecto[1],
                "descripcion": datos_proyecto[2],
                "fecha_de_inicio": datos_proyecto[3]
            }

            for key, value in datos_obj.items():
                if key in self.entries and key != "contrasena":
                    self.entries[key].delete(0, tk.END)
                    self.entries[key].insert(0, value)


    def guardar_proyecto(self):
        data = {key: entry.get() for key, entry in self.entries.items()}


        # Requisito: Validación de Entradas Seguras
        if not all([data['nombre'], data['descripcion'], data['fecha_de_inicio']]):
            messagebox.showerror("Error de Validación",
                                 "Los campos Nombre, Descripcion y Fecha de inicio son obligatorios.")
            return

        # Lógica de persistencia REAL (Crear/Actualizar en DB) iría aquí (usando la clase Usuario y DBManager)
        nuevo_proyecto = Proyectos(data['nombre'], data['descripcion'], data['fecha_de_inicio'])
        nuevo_proyecto.ingresar_nuevo_proyecto()

        messagebox.showinfo("Exito!", "Proyecto ingresado correctamente!")



        if self.callback:
            self.callback()  # Refresca el listado en el Dashboard

        self.destroy()

    def actualizar_proyecto(self):
        data = {key: entry.get() for key, entry in self.entries.items()}

        # Requisito: Validación de Entradas Seguras
        if not all([data['nombre'], data['descripcion'], data['fecha_de_inicio']]):
            messagebox.showerror("Error de Validación",
                                 "Los campos Nombre, Descripcion y Fecha de Inicio son obligatorios.")
            return
        proyecto_a_editar = Proyectos(data['nombre'], data['descripcion'], data['fecha_de_inicio'])
        proyecto_a_editar.editar_proyecto(self.proyecto_id)

        messagebox.showinfo("Listo", "Proyecto actualizado correctamente!")

        if self.callback:
            self.callback()  # Refresca el listado en el Dashboard

        self.destroy()
    def guardar_editar_proyecto(self):

        if self.proyecto_id:
            self.actualizar_proyecto()
        else:
            self.guardar_proyecto()
