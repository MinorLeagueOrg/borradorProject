import tkinter as tk
from tkinter import ttk, messagebox
from cruds.crud_empleado import buscar_informacion_de_los_empleados, eliminar_empleado
from .ingreso_form import IngresoForm


class GestionIngresosDeHorasTrabajadasFrame(ttk.Frame):
    def __init__(self, master, controller, id_empleado):
        super().__init__(master, padding="10")
        self.controller = controller
        self.pack(fill='both', expand=True)
        self.empleados_tree = None
        self.crear_widgets()
        self.id_empleado = id_empleado

    def crear_widgets(self):
        ttk.Label(self, text="Ingresar horas de trabajo",
                  font=("Helvetica", 16, "bold"), foreground='#2D3748').pack(pady=(0,25), anchor='w')


        botones_frame = ttk.Frame(self)
        botones_frame.pack(fill='x', pady=10)

        ttk.Button(botones_frame, text="➕ Ingresar horas", style='Action.TButton',
                   command=self.abrir_formulario_crear).pack(side='left', padx=5)


    def abrir_formulario_crear(self):
        IngresoForm(self.master, empleado_id=self.id_empleado, callback=None)





