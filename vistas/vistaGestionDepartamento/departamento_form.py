import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional
from cruds.crud_departamentos import buscar_departamento, editar_departamento, buscar_departamento_por_nombre
from cruds.crud_empleado import buscar_todos_los_nombres_de_empleados, buscar_empleado_por_nombre
from classes.Departamentos import Departamentos


class DepartamentoForm(tk.Toplevel):
    """Ventana emergente para crear o editar un departamento."""

    def __init__(self, master, id_departamento: Optional[int] = None, callback=None):
        super().__init__(master)
        self.entries = None
        self.master = master
        self.gerente_var = None
        self.gerente_combo = None
        self.id_departamento = id_departamento
        self.callback = callback

        self.title_text = "Crear Nuevo Departamento" if id_departamento is None else f"Editar Departamento ID: {id_departamento}"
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

        if self.id_departamento is not None:
            self.cargar_datos_simulados(self.id_departamento)

    def crear_widgets(self):
        main_frame = ttk.Frame(self, padding="30")  # Más padding
        main_frame.pack(fill='both', expand=True)

        ttk.Label(main_frame, text=self.title_text, font=("Helvetica", 16, "bold"),
                  foreground='#2D3748').grid(row=0, column=0, columnspan=2, pady=(0, 25), sticky="w")

        # Configuración de la cuadrícula
        main_frame.grid_columnconfigure(0, weight=0)  # Etiqueta fija
        main_frame.grid_columnconfigure(1, weight=1)  # Entrada expandible

        campos = [
            ("Nombre del departamento:", "nombre"),
            ("Descripcion:", "descripcion"),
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
        ttk.Label(main_frame, text="Gerente:", width=30).grid(row=row_num, column=0, sticky="w", pady=7)
        self.gerente_var = tk.StringVar()
        data_gerentes = buscar_todos_los_nombres_de_empleados()
        self.gerente_combo = ttk.Combobox(main_frame, textvariable=self.gerente_var,
                                       values=data_gerentes,
                                       state='readonly')
        self.gerente_combo.grid(row=row_num, column=1, sticky="ew", pady=7)
        self.gerente_combo.current(0)
        row_num += 1

        # Botón Guardar (con estilo Accent)
        btn_guardar = ttk.Button(main_frame, text="Guardar Cambios" if self.id_departamento else "Crear Departamento",
                                 command=self.guardar_editar_departamento, style='Accent.TButton')
        btn_guardar.grid(row=row_num, column=0, columnspan=2, pady=30, sticky="n")

    def cargar_datos_simulados(self, id_empleado: int):

        datos_departamento = buscar_departamento(id_empleado)
        if datos_departamento:
            datos_obj = {
                "nombre" : datos_departamento[1],
                "descripcion" : datos_departamento[2],
                "gerente" : datos_departamento[3]
            }

            for key, value in datos_obj.items():
                if key in self.entries and key != "contrasena":
                    self.entries[key].delete(0, tk.END)
                    self.entries[key].insert(0, value)

    def guardar_departamento(self):
        """Valida y simula el guardado de los datos."""
        data = {key: entry.get() for key, entry in self.entries.items()}
        gerente = self.gerente_var.get()

        # Requisito: Validación de Entradas Seguras
        if not all([data['nombre'], data['descripcion'], gerente]):
            messagebox.showerror("Error de Validación",
                                 "Los campos Nombre, Descripcion y Gerente son obligatorios.")
            return
        gerente_limpio = gerente.strip('{}')

        # Lógica de persistencia REAL (Crear/Actualizar en DB) iría aquí (usando la clase Usuario y DBManager)
        nuevo_departamento = Departamentos(data['nombre'], data['descripcion'], gerente_limpio)
        nuevo_departamento.crear_departamento()
        messagebox.showinfo("Exito!", "Departamento ingresado correctamente!")

        if self.callback:
            self.callback()  # Refresca el listado en el Dashboard

        self.destroy()

    def actualizar_departamento(self):
        data = {key: entry.get() for key, entry in self.entries.items()}

        gerente = self.gerente_var.get()
        gerente_limpio = gerente.strip('{}')
        empleado = buscar_empleado_por_nombre(gerente_limpio)
        print(self.id_departamento)

        if empleado:
            id_empleado = empleado[0]
            editar_departamento(data['nombre'], data['descripcion'], id_empleado, self.id_departamento)

        # Requisito: Validación de Entradas Seguras
        if not all([data['nombre'], data['descripcion'], self.gerente_var]):
            messagebox.showerror("Error de Validación",
                                 "Los campos Nombre, Descripcion y Gerente son obligatorios.")
            return


        messagebox.showinfo("Listo", "Departamento actualizado correctamente!")

        if self.callback:
            self.callback()  # Refresca el listado en el Dashboard

        self.destroy()

    def guardar_editar_departamento(self):

        if self.id_departamento:
            self.actualizar_departamento()
        else:
            self.guardar_departamento()
