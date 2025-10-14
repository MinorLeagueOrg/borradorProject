import tkinter as tk
from tkinter import ttk, messagebox
from cruds.crud_empleado import buscar_empleado
from cruds.crud_consultas_indicadores import insertar_consulta_indicador, buscar_todas_las_consultas
import requests


class GestionConsultasIndicadoresFrame(ttk.Frame):
    def __init__(self, master, controller, usuario):
        super().__init__(master, padding="10")
        self.controller = controller
        self.pack(fill='both', expand=True)
        self.indicador_var = tk.StringVar(self)
        self.usuario = buscar_empleado(usuario)
        self.indicador_combo = None
        self.consultas_tree = None
        self.crear_widgets()




    def crear_widgets(self):
        ttk.Label(self, text="Consultas de indicadores",
                  font=("Helvetica", 16, "bold"), foreground='#2D3748').pack(pady=(0, 25), anchor='w')

        # Columnas para el Treeview
        columnas = ["ID", "Fecha", "Tipo_indicador", "Consultado_por", "fecha_consulta"]
        # Simulación de datos para que el listado no falle al iniciar
        datos = [
            (1, "2025-10-12", "UF", "Juan Pérez"),
            (2, "2025-10-11", "Dólar", "Ana Gómez"),
        ]

        self.crear_panel_control()  # Llamada para crear el Combobox y Botón
        self.crear_panel_listado(columnas, datos, 'Consulta')

        # Cargar los datos después de que se ha creado el Treeview
        self.cargar_datos_consultas()

    def crear_panel_control(self):
        control_frame = ttk.Frame(self)
        control_frame.pack(fill='x', pady=5, anchor='n')
        ttk.Label(control_frame, text="Seleccionar Indicador:").pack(side='left',
                                                                                               padx=(0, 10))

        datosIndicadores = ["uf", "ivp", "dolar", "euro", "ipc", "utm"]

        # Crear Combobox
        self.indicador_combo = ttk.Combobox(
            control_frame,
            textvariable=self.indicador_var,
            values=datosIndicadores,
            state='readonly',
            width=20
        )
        # El Combobox usa pack dentro del control_frame
        self.indicador_combo.pack(side='left', padx=5)
        self.indicador_combo.set(datosIndicadores[0])  # Usar .set() en lugar de .current() con StringVar

        # Botón de búsqueda
        ttk.Button(
            control_frame,
            text="Buscar Valor",
            style='Action.TButton',
            command=self.buscar_indicador
        ).pack(side='left', padx=15)

    def crear_panel_listado(self, columnas, datos, entidad):
        listado_frame = ttk.LabelFrame(self, text=f"Historial de {entidad}s", padding="15")
        listado_frame.pack(fill='both', expand=True, pady=10)

        # Definición de columnas con el nombre que usarás en el Treeview
        tree_columns = ("id", "fecha", "tipo_indicador", "consultado_por", "valor", "fecha_consulta")
        self.consultas_tree = ttk.Treeview(listado_frame, columns=tree_columns, show='headings', style='Treeview')

        # Encabezados
        self.consultas_tree.heading("id", text="ID")
        self.consultas_tree.heading("fecha", text="Fecha")
        self.consultas_tree.heading("tipo_indicador", text="Tipo de indicador")
        self.consultas_tree.heading("consultado_por", text="Consultado por")
        self.consultas_tree.heading("valor", text="Valor")
        self.consultas_tree.heading("fecha_consulta", text="Fecha de consulta")

        # Columnas
        self.consultas_tree.column("id", width=80, anchor=tk.CENTER)
        self.consultas_tree.column("fecha", width=80, anchor=tk.CENTER)
        self.consultas_tree.column("tipo_indicador", width=220, anchor=tk.CENTER)
        self.consultas_tree.column("consultado_por", width=150, anchor=tk.CENTER)
        self.consultas_tree.column("valor", width=90, anchor=tk.CENTER)
        self.consultas_tree.column("fecha_consulta", width=80, anchor=tk.CENTER)

        # Scrollbar y empaquetamiento final
        scrollbar = ttk.Scrollbar(listado_frame, orient="vertical", command=self.consultas_tree.yview)
        self.consultas_tree.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side='right', fill='y')
        self.consultas_tree.pack(side='left', fill='both', expand=True)

    def cargar_datos_consultas(self):
        self.consultas_tree.delete(*self.consultas_tree.get_children())

        datos =buscar_todas_las_consultas()

        for item in datos:
            self.consultas_tree.insert('', tk.END, values=item)

    def buscar_indicador(self):
        # El indicador seleccionado se obtiene de la StringVar
        indicador_seleccionado = self.indicador_var.get()

        url = f"https://mindicador.cl/api/{indicador_seleccionado}"
        try:
             response = requests.get(url)
             data = response.json()
             datos = (f"El indicador {data['nombre']} con la unidad de medida en {data['unidad_medida']} "
                      f"a la fecha {data['serie'][0]['fecha']} tiene el valor de: {data['serie'][0]['valor']}")
             messagebox.showinfo(title="Indicador", message=datos)

             insertar_consulta_indicador(data['serie'][0]['fecha'],data['nombre'],self.usuario[0],float(data['serie'][0]['valor']) )
             self.cargar_datos_consultas()
        except Exception as e:
             messagebox.showerror("Error de API", f"No se pudo obtener el indicador. Error: {e}")