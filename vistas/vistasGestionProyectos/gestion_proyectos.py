import tkinter as tk
from tkinter import ttk, messagebox
from .proyecto_form import ProyectoForm
from cruds.crud_proyectos import buscar_los_proyectos, eliminar_proyecto
from .asignaciones_proyectos_form import AsignacionForm
from .vistas_asignaciones import VistaProyectosAsignacionesFrame



class GestionProyectosFrame(ttk.Frame):
    def __init__(self, master, controller):
        super().__init__(master, padding="10")
        self.controller = controller
        self.pack(fill='both', expand=True)
        self.proyectos_tree = None
        self.crear_widgets()
        self.content_frame = None

    def crear_widgets(self):
        ttk.Label(self, text="Gestion de proyectos",
                  font=("Helvetica", 16, "bold"), foreground='#2D3748').pack(pady=(0,25), anchor='w')
        columnas = ["ID", "Nombre", "Descripcion", "Fecha de inicio contrato." ]
        datos = buscar_los_proyectos()

        if datos:
            self.crear_panel_listado(columnas, datos, 'Proyectos')
        else:
            messagebox.showerror("Error!", "Error al mostrar los datos de la BDD.")

    def crear_panel_listado(self, columnas, datos, entidad):

        listado_frame = ttk.LabelFrame(self, text=f"Listado de {entidad}s", padding="15")
        listado_frame.pack(fill='both', expand=True, pady=10)

        columnas = ("id", "nombre", "descripcion", "fecha_de_inicio")
        self.proyectos_tree = ttk.Treeview(listado_frame, columns=columnas, show='headings', style='Treeview')

        self.proyectos_tree.heading("id", text="ID")
        self.proyectos_tree.heading("nombre", text="Nombre proyecto")
        self.proyectos_tree.heading("descripcion", text="Descripcion")
        self.proyectos_tree.heading("fecha_de_inicio", text="Fecha de inicio")

        self.proyectos_tree.column("id", width=80, anchor=tk.CENTER)
        self.proyectos_tree.column("nombre", width=200, anchor=tk.W)
        self.proyectos_tree.column("descripcion", width=120, anchor=tk.CENTER)
        self.proyectos_tree.column("fecha_de_inicio", width=150, anchor=tk.CENTER)

        # Scrollbar y empaquetamiento final
        scrollbar = ttk.Scrollbar(listado_frame, orient="vertical", command=self.proyectos_tree.yview)
        self.proyectos_tree.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side='right', fill='y')
        self.proyectos_tree.pack(side='left', fill='both', expand=True)

        botones_frame = ttk.Frame(self)
        botones_frame.pack(fill='x', pady=10)

        ttk.Button(botones_frame, text="➕ Agregar Proyecto", style='Action.TButton',
                   command=self.abrir_formulario_crear).pack(side='left', padx=5)
        ttk.Button(botones_frame, text="✏️ Editar Proyecto", style='Action.TButton',
                   command=self.abrir_formulario_editar).pack(side='left', padx=5)
        ttk.Button(botones_frame, text="❌ Eliminar Proyecto", style='Action.TButton',
                   command=self.eliminar_proyecto).pack(side='left', padx=5)
        ttk.Button(botones_frame, text="➕ Asignar Proyecto", style='Action.TButton',
                   command=self.abrir_asignacion_proyectos).pack(side='left', padx=5)
        ttk.Button(botones_frame, text="👁️ Ver Asignaciones", style='Action.TButton',
                   command=self.abrir_vista_asignacion_proyectos).pack(side='left', padx=5)

        self.cargar_datos_proyectos()

    def cargar_datos_proyectos(self):
        self.proyectos_tree.delete(*self.proyectos_tree.get_children())

        datos_proyectos = buscar_los_proyectos()

        for item in datos_proyectos:
            self.proyectos_tree.insert('', tk.END, values=item)

    def abrir_formulario_crear(self):
        ProyectoForm(self.master, proyecto_id=None, callback=self.cargar_datos_proyectos)

    def abrir_formulario_editar(self):
        seleccion = self.proyectos_tree.selection()
        if seleccion:
            proyecto_id = self.proyectos_tree.item(seleccion)['values'][0]
            ProyectoForm(self.master, proyecto_id=proyecto_id, callback=self.cargar_datos_proyectos)
        else:
            messagebox.showwarning("Advertencia", "Selecciona un proyecto para editar.")

    def eliminar_proyecto(self):
        seleccion = self.proyectos_tree.selection()
        if seleccion:
            id_proyecto = self.proyectos_tree.item(seleccion)['values'][0]

            respuesta = messagebox.askyesno("Confirmar Eliminación",
                                       f"¿Estás seguro de que deseas eliminar el proyecto ID {id_proyecto}?")
            if respuesta:
                eliminar_proyecto(id_proyecto)
                messagebox.showinfo("Adios!", "Proyecto eliminado correctamente.")
                self.cargar_datos_proyectos()

            else:
                self.cargar_datos_proyectos()
        else:
            messagebox.showwarning("Advertencia", "Selecciona un proyecto para eliminar.")

    def abrir_asignacion_proyectos(self):

        seleccion = self.proyectos_tree.selection()
        if seleccion:
            id_proyecto = self.proyectos_tree.item(seleccion)['values'][0]

            AsignacionForm(self.master, id_proyecto, callback=self.cargar_datos_proyectos)
        else:
            messagebox.showwarning("Advertencia", "Selecciona un proyecto para asignar.")

    def abrir_vista_asignacion_proyectos(self):
        seleccion = self.proyectos_tree.selection()
        if seleccion:
            id_proyecto = self.proyectos_tree.item(seleccion)['values'][0]

            self.controller.mostrar_vista_con_args("Ver Asignaciones", id_proyecto = id_proyecto)
        else:
            messagebox.showwarning("Advertencia!","Necesita elegir un proyecto para ver sus asignaciones")





