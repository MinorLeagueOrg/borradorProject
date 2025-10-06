import tkinter as tk
from tkinter import ttk, messagebox
from .proyecto_form import ProyectoForm
from cruds.crud_proyectos import desasignar_proyecto, buscar_asignaciones_proyectos
from .asignaciones_proyectos_form import AsignacionForm



class VistaProyectosAsignacionesFrame(ttk.Frame):
    def __init__(self, master, controller, id_proyecto: int = None, **kwargs):
        super().__init__(master, padding="10")
        self.id_proyecto = kwargs.get('id_proyecto', id_proyecto)
        self.controller = controller
        self.pack(fill='both', expand=True)
        self.proyectos_tree = None
        self.crear_widgets()

    def crear_widgets(self):
        ttk.Label(self, text="Vista de asignacion de proyecto",
                  font=("Helvetica", 16, "bold"), foreground='#2D3748').pack(pady=(0,25), anchor='w')
        columnas = ["ID", "Nombre del proyecto", "Empleado" ]
        print(self.id_proyecto)
        datos = buscar_asignaciones_proyectos(self.id_proyecto)
        botones_frame = ttk.Frame(self)
        botones_frame.pack(fill='x', pady=0)

        ttk.Button(botones_frame, text="Volver atras", style='Action.TButton',
                   command=self.volver_a_proyectos).pack(side='right')

        if datos:
            self.crear_panel_listado(columnas, datos, 'Asignacion de proyectos')
        else:
            messagebox.showwarning("Lo sentimos!", "El proyecto seleccionado no tiene ninguna asignacion")
            self.controller.mostrar_vista("Gestionar Proyectos")

        botones_frame = ttk.Frame(self)
        botones_frame.pack(fill='x', pady=0)

        ttk.Button(botones_frame, text="Desaginar empleado", style='Action.TButton',
                   command=self.desasignar_empledo_de_proyecto).pack(side='right')

    def crear_panel_listado(self, columnas, datos, entidad):

        listado_frame = ttk.LabelFrame(self, text=f"Listado de {entidad}s", padding="15")
        listado_frame.pack(fill='both', expand=True, pady=10)

        columnas = ("id", "nombre_del_proyecto", "nombre_del_empleado")
        self.proyectos_tree = ttk.Treeview(listado_frame, columns=columnas, show='headings', style='Treeview')

        self.proyectos_tree.heading("id", text="ID")
        self.proyectos_tree.heading("nombre_del_proyecto", text="Nombre proyecto")
        self.proyectos_tree.heading("nombre_del_empleado", text="Nombre empleado")

        self.proyectos_tree.column("id", width=80, anchor=tk.CENTER)
        self.proyectos_tree.column("nombre_del_proyecto", width=200, anchor=tk.W)
        self.proyectos_tree.column("nombre_del_empleado", width=120, anchor=tk.CENTER)

        # Scrollbar y empaquetamiento final
        scrollbar = ttk.Scrollbar(listado_frame, orient="vertical", command=self.proyectos_tree.yview)
        self.proyectos_tree.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side='right', fill='y')
        self.proyectos_tree.pack(side='left', fill='both', expand=True)


        self.cargar_datos_asignaciones()

    def cargar_datos_asignaciones(self):
        self.proyectos_tree.delete(*self.proyectos_tree.get_children())
        datos_proyectos = buscar_asignaciones_proyectos(self.id_proyecto)
        print(datos_proyectos)

        for item in datos_proyectos:
            self.proyectos_tree.insert('', tk.END, values=item)

    def volver_a_proyectos(self):
        self.controller.mostrar_vista("Gestionar Proyectos")

    def desasignar_empledo_de_proyecto(self):
        selection = self.proyectos_tree.selection()
        if selection:
            id_asigna_pro = self.proyectos_tree.item(selection)['values'][0]
            try:
                respuesta = messagebox.askyesno("Advertencia!", "Deseas desasignar este empleado del proyecto?")
                if respuesta:
                    desasignar_proyecto(id_asigna_pro)
                    messagebox.showinfo("Proyecto desaginado", "El empleado ha sido removido del proyecto.")
                    self.controller.mostrar_vista_con_args("Ver Asignaciones", id_proyecto = self.id_proyecto)
                else:
                    self.controller.mostrar_vista_con_args("Ver Asignaciones", id_proyecto=self.id_proyecto)

            except Exception as e:
                messagebox.showerror("Error", f"Error: {e}")
        else:
            messagebox.showwarning("Atencion", "Debes de seleccionar una asignacion!.")






