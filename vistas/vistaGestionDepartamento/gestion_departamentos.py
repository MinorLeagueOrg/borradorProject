import tkinter as tk
from tkinter import ttk, messagebox
from cruds.crud_empleado import buscar_informacion_de_los_empleados, eliminar_empleado
from cruds.crud_departamentos import buscar_all_departamentos, eliminar_departamento
from .departamento_form import DepartamentoForm


class GestionDepartamentosFrame(ttk.Frame):
    def __init__(self, master, controller):
        super().__init__(master, padding="10")
        self.controller = controller
        self.pack(fill='both', expand=True)
        self.departamentos_tree = None
        self.crear_widgets()

    def crear_widgets(self):
        ttk.Label(self, text="Gestion de departamentos",
                  font=("Helvetica", 16, "bold"), foreground='#2D3748').pack(pady=(0,25), anchor='w')
        columnas = ["ID", "Nombre", "Descripcion","Gerente"]
        datos = buscar_all_departamentos()

        if datos:
            self.crear_panel_listado(columnas, datos, 'Departamentos')
        else:
            messagebox.showerror("Error!", "Error al mostrar los datos de la BDD.")

    def crear_panel_listado(self, columnas, datos, entidad):

        listado_frame = ttk.LabelFrame(self, text=f"Listado de {entidad}s", padding="15")
        listado_frame.pack(fill='both', expand=True, pady=10)

        columnas = ("id_depto", "nombre", "descripcion", "gerente")
        self.departamentos_tree = ttk.Treeview(listado_frame, columns=columnas, show='headings', style='Treeview')

        self.departamentos_tree.heading("id_depto", text="ID")
        self.departamentos_tree.heading("nombre", text="Nombre")
        self.departamentos_tree.heading("descripcion", text="Descripcion")
        self.departamentos_tree.heading("gerente", text="Gerente")

        self.departamentos_tree.column("id_depto", width=80, anchor=tk.CENTER)
        self.departamentos_tree.column("nombre", width=200, anchor=tk.W)
        self.departamentos_tree.column("descripcion", width=120, anchor=tk.CENTER)
        self.departamentos_tree.column("gerente", width=150, anchor=tk.CENTER)

        # Scrollbar y empaquetamiento final
        scrollbar = ttk.Scrollbar(listado_frame, orient="vertical", command=self.departamentos_tree.yview)
        self.departamentos_tree.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side='right', fill='y')
        self.departamentos_tree.pack(side='left', fill='both', expand=True)

        botones_frame = ttk.Frame(self)
        botones_frame.pack(fill='x', pady=10)

        ttk.Button(botones_frame, text="➕ Agregar Departamento", style='Action.TButton',
                   command=self.abrir_formulario_crear).pack(side='left', padx=5)
        ttk.Button(botones_frame, text="✏️ Editar Departamento", style='Action.TButton',
                   command=self.abrir_formulario_editar).pack(side='left', padx=5)
        ttk.Button(botones_frame, text="❌ Eliminar Departamento", style='Action.TButton',
                   command=self.eliminar_departamentos).pack(side='left', padx=5)

        self.cargar_datos_departamentos()

    def cargar_datos_departamentos(self):
        self.departamentos_tree.delete(*self.departamentos_tree.get_children())

        datos_departamento = buscar_all_departamentos()

        for item in datos_departamento:
            self.departamentos_tree.insert('', tk.END, values=item)

    def abrir_formulario_crear(self):
        DepartamentoForm(self.master, id_departamento=None, callback=self.cargar_datos_departamentos)

    def abrir_formulario_editar(self):
        seleccion = self.departamentos_tree.selection()
        if seleccion:
            id_departamento = self.departamentos_tree.item(seleccion)['values'][0]
            DepartamentoForm(self.master, id_departamento=id_departamento, callback=self.cargar_datos_departamentos)
        else:
            messagebox.showwarning("Advertencia", "Selecciona un departamento para editar.")

    def eliminar_departamentos(self):
        seleccion = self.departamentos_tree.selection()
        if seleccion:
            id_departamento = self.departamentos_tree.item(seleccion)['values'][0]

            respuesta = messagebox.askyesno("Confirmar Eliminación",
                                       f"¿Estás seguro de que deseas eliminar al departamento ID {id_departamento}?")
            if respuesta:
                eliminar_departamento(id_departamento)
                messagebox.showinfo("Adios!", "Departamento eliminado correctamente.")
                self.cargar_datos_departamentos()

            else:
                self.cargar_datos_departamentos()
        else:
            messagebox.showwarning("Advertencia", "Selecciona un departamento para eliminar.")




