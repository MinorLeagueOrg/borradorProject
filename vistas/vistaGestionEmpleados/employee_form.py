import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional
from cruds.crud_roles import buscar_roles, buscar_rol_por_nombre
from cruds.crud_departamentos import buscar_todos_los_departamentos, buscar_departamento, buscar_departamento_por_nombre
from classes.Usuarios import Usuario
from cruds.crud_empleado import buscar_empleado, editar_empleado
from utils.validar_contrasena import hashear_contrasena
from datetime import datetime
from tkcalendar import Calendar, DateEntry


class EmployeeForm(tk.Toplevel):
    """Ventana emergente para crear o editar un Empleado."""

    def __init__(self, master, empleado_id: Optional[int] = None, callback=None):
        super().__init__(master)
        self.depto_combo = None
        self.depto_var = None
        self.role_combo = None
        self.role_var = None
        self.entries = None
        self.master = master
        self.empleado_id = empleado_id
        self.callback = callback
        self.fecha_var = tk.StringVar(self)
        self.fecha_combo = None
        self.calendario = None

        self.title_text = "Crear Nuevo Empleado" if empleado_id is None else f"Editar Empleado ID: {empleado_id}"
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

        if self.empleado_id is not None:
            self.cargar_datos_simulados(self.empleado_id)

    def crear_widgets(self):
        main_frame = ttk.Frame(self, padding="30")  # Más padding
        main_frame.pack(fill='both', expand=True)

        ttk.Label(main_frame, text=self.title_text, font=("Helvetica", 16, "bold"),
                  foreground='#2D3748').grid(row=0, column=0, columnspan=2, pady=(0, 25), sticky="w")

        # Configuración de la cuadrícula
        main_frame.grid_columnconfigure(0, weight=0)  # Etiqueta fija
        main_frame.grid_columnconfigure(1, weight=1)  # Entrada expandible

        if self.empleado_id is not None:

            campos = [
                ("Nombre Completo:", "nombre"),
                ("Dirección:", "direccion"),
                ("Teléfono:", "telefono"),
                ("Email:", "email"),
                ("Salario (ej. 65000.00):", "salario")
            ]
        else:
        # Campos de texto y entrada
            campos = [
                ("Nombre Completo:", "nombre"),
                ("Dirección:", "direccion"),
                ("Teléfono:", "telefono"),
                ("Email:", "email"),
                ("Salario (ej. 65000.00):", "salario"),
                #("Fecha de Inicio (YYYY-MM-DD):", "fecha_de_inicio"),
                ("Username (Login):", "username"),
                ("Contraseña:", "contrasena")
            ]

        self.entries = {}
        row_num = 1
        for label_text, key in campos:

            ttk.Label(main_frame, text=label_text, width=30).grid(row=row_num, column=0, sticky="w", pady=7)  # Más pady

            entry = ttk.Entry(main_frame, width=50)  # Mayor ancho
            entry.grid(row=row_num, column=1, sticky="ew", pady=7)
            self.entries[key] = entry

            if key == "contrasena":
                entry.config(show="*")

            row_num += 1
        if self.empleado_id is None:
            ttk.Label(main_frame, text="Fecha de Inicio:", width=30).grid(row=row_num, column=0, sticky="w", pady=7)

            self.calendario = DateEntry(main_frame, selectmode='day', maxdate=datetime.today(), date_pattern='yyyy-mm-dd')  # Ajustes de estilo opcionales

            self.calendario.grid(row=row_num, column=1, sticky="ew", pady=7)
            row_num += 1

        # Campos con Select (Combobox)
            ttk.Label(main_frame, text="Rol:", width=30).grid(row=row_num, column=0, sticky="w", pady=7)
            self.role_var = tk.StringVar()
            data_roles = buscar_roles()
            self.role_combo = ttk.Combobox(main_frame, textvariable=self.role_var,
                                           values=data_roles,
                                           state='readonly')
            self.role_combo.grid(row=row_num, column=1, sticky="ew", pady=7)
            self.role_combo.current(0)
            row_num += 1

        ttk.Label(main_frame, text="Departamento:", width=30).grid(row=row_num, column=0, sticky="w", pady=7)
        self.depto_var = tk.StringVar()
        data_depto = buscar_todos_los_departamentos()
        self.depto_combo = ttk.Combobox(main_frame, textvariable=self.depto_var,
                                        values=data_depto,
                                        state='readonly')
        self.depto_combo.grid(row=row_num, column=1, sticky="ew", pady=7)
        self.depto_combo.current(0)
        row_num += 1


        # Botón Guardar (con estilo Accent)
        btn_guardar = ttk.Button(main_frame, text="Guardar Cambios" if self.empleado_id else "Crear Empleado",
                                 command=self.guardar_editar_empleado, style='Accent.TButton')
        btn_guardar.grid(row=row_num, column=0, columnspan=2, pady=30, sticky="n")

    def cargar_datos_simulados(self, empleado_id: int):
        print(f"Cargando datos del empleado ID {empleado_id}...")

        datos_empleado = buscar_empleado(empleado_id)
        if datos_empleado:
            datos_obj = {
                "nombre" : datos_empleado[1],
                "direccion": datos_empleado[2],
                "telefono": datos_empleado[3],
                "email": datos_empleado[4],
                "salario": datos_empleado[6],
                "fecha_de_inicio": datos_empleado[5],
                "username": datos_empleado[10],
                "contrasena": datos_empleado[11],

            }

            for key, value in datos_obj.items():
                if key in self.entries and key != "contrasena":
                    self.entries[key].delete(0, tk.END)
                    self.entries[key].insert(0, value)


    def guardar_empleado(self):
        """Valida y simula el guardado de los datos."""
        data = {key: entry.get() for key, entry in self.entries.items()}
        departamento = self.depto_var.get()

        rol = self.role_var.get()
        try:
            departamento_limpio = departamento.strip('{}')\

            id_departamento = buscar_departamento_por_nombre(departamento_limpio)

            id_rol = buscar_rol_por_nombre(rol)
            contrasena_segura = hashear_contrasena(data['contrasena'])
            salario_seguro = hashear_contrasena(data['salario'])


            # Requisito: Validación de Entradas Seguras
            if not all([data['nombre'], data['email'], data['username'], data['salario']]):
                messagebox.showerror("Error de Validación",
                                     "Los campos Nombre, Email, Username y Salario son obligatorios.")
                return

            # Lógica de persistencia REAL (Crear/Actualizar en DB) iría aquí (usando la clase Usuario y DBManager)
            nuevo_usuario = Usuario(data['username'], contrasena_segura, salario_seguro, self.calendario.get(), id_departamento[0], data['nombre'], data['email'],data['telefono'], data['direccion'], id_rol[0], )
            nuevo_usuario.crear_usuario()
            messagebox.showinfo("Exito!", "Usuario ingresado correctamente!")
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")





        if self.callback:
            self.callback()  # Refresca el listado en el Dashboard

        self.destroy()

    def actualizar_empleado(self):
        data = {key: entry.get() for key, entry in self.entries.items()}
        departamento = self.depto_var.get()
        departamento_limpio = departamento.strip("{}")
        id_departamento = buscar_departamento_por_nombre(departamento_limpio)

        # Requisito: Validación de Entradas Seguras
        if not all([data['nombre'], data['email'], data['salario']]):
            messagebox.showerror("Error de Validación",
                                 "Los campos Nombre, Email y Salario son obligatorios.")
            return

        editar_empleado(data['nombre'], data['direccion'],data['telefono'],data['email'], float(data['salario']), id_departamento[0], self.empleado_id)
        messagebox.showinfo("Listo", "Empleado actualizado correctamente!")

        if self.callback:
            self.callback()  # Refresca el listado en el Dashboard

        self.destroy()
    def guardar_editar_empleado(self):

        if self.empleado_id:
            self.actualizar_empleado()
        else:
            self.guardar_empleado()
