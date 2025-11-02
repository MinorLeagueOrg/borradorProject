import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional
from cruds.crud_empleado import buscar_todos_los_nombres_de_empleados, buscar_empleado_por_nombre
from cruds.crud_proyectos import buscar_nombre_de_proyectos, asignar_proyecto


class AsignacionForm(tk.Toplevel):
    """Ventana emergente para crear o editar un Empleado."""

    def __init__(self, master, id_proyecto: Optional[int] = None, callback=None):
        super().__init__(master)
        self.empleado_combo = None
        self.empleado_var = None
        self.proyecto_combo = None
        self.proyecto_var = None
        self.entries = None
        self.master = master
        self.id_proyecto = id_proyecto
        self.callback = callback

        self.title_text = "Asignar proyecto a empleados"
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



        self.entries = {}
        row_num = 1

        # Campos con Select (Combobox)
        ttk.Label(main_frame, text="Proyecto:", width=30).grid(row=row_num, column=0, sticky="w", pady=7)
        self.proyecto_var = tk.StringVar()
        data_proyectos = buscar_nombre_de_proyectos()
        self.proyecto_combo = ttk.Combobox(main_frame, textvariable=self.empleado_var,
                                       values=data_proyectos,
                                       state='disabled')
        self.proyecto_combo.grid(row=row_num, column=1, sticky="ew", pady=7)
        self.proyecto_combo.current(0)
        row_num += 1

        ttk.Label(main_frame, text="Empleado:", width=30).grid(row=row_num, column=0, sticky="w", pady=7)
        self.empleado_var = tk.StringVar()
        data_empleados = buscar_todos_los_nombres_de_empleados()
        self.empleado_combo = ttk.Combobox(main_frame, textvariable=self.empleado_var,
                                        values=data_empleados,
                                        state='readonly')
        self.empleado_combo.grid(row=row_num, column=1, sticky="ew", pady=7)
        self.empleado_combo.current(0)
        row_num += 1

        # Botón Guardar (con estilo Accent)
        btn_guardar = ttk.Button(main_frame, text="Asignar proyecto.",
                                 command=self.asignar_proyecto_em, style='Accent.TButton')
        btn_guardar.grid(row=row_num, column=0, columnspan=2, pady=30, sticky="n")



    def asignar_proyecto_em(self):
        nombre_empleado = self.empleado_var.get()
        nombre_limpio = nombre_empleado.strip("{}")
        info_empleado = buscar_empleado_por_nombre(nombre_limpio)
        if info_empleado:
            id_empleado = info_empleado[0]
            try:
                asignar_proyecto(id_empleado, self.id_proyecto)
            except Exception as e:
                messagebox.showerror("Error", e)

            respuesta = messagebox.askyesno("Asignar proyecto", "Deseas asignar otro empleado a este proyecto?")
            if not respuesta:
                self.destroy()


