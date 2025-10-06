import tkinter as tk
from tkinter import ttk, messagebox
from cruds.crud_empleado import buscar_informacion_de_los_empleados, eliminar_empleado
from .employee_form import EmployeeForm


class GestionEmpleadosFrame(ttk.Frame):
    def __init__(self, master, controller):
        super().__init__(master, padding="10")
        self.controller = controller
        self.pack(fill='both', expand=True)
        self.empleados_tree = None
        self.crear_widgets()

    def crear_widgets(self):
        ttk.Label(self, text="Gestion de empleados",
                  font=("Helvetica", 16, "bold"), foreground='#2D3748').pack(pady=(0,25), anchor='w')
        columnas = ["ID", "Nombre", "Telefono","Email", "Fecha de inicio contrato." ]
        datos = buscar_informacion_de_los_empleados()
        print(datos)

        if datos:
            self.crear_panel_listado(columnas, datos, 'Empleados')
        else:
            messagebox.showerror("Error!", "Error al mostrar los datos de la BDD.")

    def crear_panel_listado(self, columnas, datos, entidad):

        listado_frame = ttk.LabelFrame(self, text=f"Listado de {entidad}s", padding="15")
        listado_frame.pack(fill='both', expand=True, pady=10)

        columnas = ("id", "nombre", "rol", "departamento", "email")
        self.empleados_tree = ttk.Treeview(listado_frame, columns=columnas, show='headings', style='Treeview')

        self.empleados_tree.heading("id", text="ID")
        self.empleados_tree.heading("nombre", text="Nombre Completo")
        self.empleados_tree.heading("rol", text="Rol")
        self.empleados_tree.heading("departamento", text="Departamento")
        self.empleados_tree.heading("email", text="Email")

        self.empleados_tree.column("id", width=80, anchor=tk.CENTER)
        self.empleados_tree.column("nombre", width=200, anchor=tk.W)
        self.empleados_tree.column("rol", width=120, anchor=tk.CENTER)
        self.empleados_tree.column("departamento", width=150, anchor=tk.CENTER)
        self.empleados_tree.column("email", width=250, anchor=tk.W)

        # Scrollbar y empaquetamiento final
        scrollbar = ttk.Scrollbar(listado_frame, orient="vertical", command=self.empleados_tree.yview)
        self.empleados_tree.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side='right', fill='y')
        self.empleados_tree.pack(side='left', fill='both', expand=True)

        botones_frame = ttk.Frame(self)
        botones_frame.pack(fill='x', pady=10)

        ttk.Button(botones_frame, text="➕ Agregar Empleado", style='Action.TButton',
                   command=self.abrir_formulario_crear).pack(side='left', padx=5)
        ttk.Button(botones_frame, text="✏️ Editar Empleado", style='Action.TButton',
                   command=self.abrir_formulario_editar).pack(side='left', padx=5)
        ttk.Button(botones_frame, text="❌ Eliminar Empleado", style='Action.TButton',
                   command=self.eliminar_empleado).pack(side='left', padx=5)

        self.cargar_datos_empleados()

    def cargar_datos_empleados(self):
        self.empleados_tree.delete(*self.empleados_tree.get_children())

        datos_empleados = buscar_informacion_de_los_empleados()

        for item in datos_empleados:
            self.empleados_tree.insert('', tk.END, values=item)

    def abrir_formulario_crear(self):
        EmployeeForm(self.master, empleado_id=None, callback=self.cargar_datos_empleados)

    def abrir_formulario_editar(self):
        seleccion = self.empleados_tree.selection()
        if seleccion:
            empleado_id = self.empleados_tree.item(seleccion)['values'][0]
            EmployeeForm(self.master, empleado_id=empleado_id, callback=self.cargar_datos_empleados)
        else:
            messagebox.showwarning("Advertencia", "Selecciona un empleado para editar.")

    def eliminar_empleado(self):
        seleccion = self.empleados_tree.selection()
        if seleccion:
            id_empleado = self.empleados_tree.item(seleccion)['values'][0]

            respuesta = messagebox.askyesno("Confirmar Eliminación",
                                       f"¿Estás seguro de que deseas eliminar al empleado ID {id_empleado}?")
            if respuesta:
                eliminar_empleado(id_empleado)
                messagebox.showinfo("Adios!", "Empleado eliminado correctamente.")
                self.cargar_datos_empleados()

            else:
                self.cargar_datos_empleados()
        else:
            messagebox.showwarning("Advertencia", "Selecciona un empleado para eliminar.")




