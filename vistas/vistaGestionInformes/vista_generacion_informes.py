import tkinter as tk
from tkinter import ttk, messagebox
from cruds.crud_empleado import buscar_todos_los_nombres_de_empleados, eliminar_empleado, buscar_empleado_por_nombre
import tkinter as tk
from tkinter import ttk, messagebox
from classes.Informes import Informes
from datetime import datetime

class GeneracionDeInformes(ttk.Frame):
    def __init__(self, master, controller, id_admin):
        super().__init__(master, padding="10")
        self.controller = controller
        self.pack(fill='both', expand=True)
        self.empleados_tree = None
        self.empleados_combo = None
        self.empleados_var = None
        self.data_empleado = None
        self.id_empleado = id_admin
        self.crear_widgets()


    def crear_widgets(self):
        ttk.Label(self, text="Generar informes",
                  font=("Helvetica", 16, "bold"), foreground='#2D3748').pack(pady=(0,25), anchor='w')

        reportes_frame = ttk.Frame(self, padding="15")
        reportes_frame.pack(fill='x', pady=10)

        row_num = 1

        ttk.Label(reportes_frame, text="Empleados:", width=30).grid(row=row_num, column=0, sticky="w", pady=7)
        self.empleados_var = tk.StringVar()
        data_empleado = buscar_todos_los_nombres_de_empleados()
        self.empleados_combo = ttk.Combobox(reportes_frame, textvariable=self.empleados_var,
                                        values=data_empleado,
                                        state='readonly')
        self.empleados_combo.grid(row=row_num, column=1, sticky="ew", pady=7)
        self.empleados_combo.current(0)
        row_num += 1

        ttk.Label(reportes_frame, text="Selecciona el tipo de informe:", font=('Helvetica', 10, 'bold')).grid(row=0,
                                                                                                              column=0,
                                                                                                              sticky='w',
                                                                                                              padx=10,
                                                                                                              pady=5)



        ttk.Button(reportes_frame, text="Generar PDF", style='Action.TButton', command=self.generar_informe_pdf).grid(row=3, column=0, padx=10,
                                                                                    pady=15, sticky='w')
        ttk.Button(reportes_frame, text="Exportar a Excel", style='Action.TButton', command=self.generar_informe_excel).grid(row=3, column=1, padx=10,
                                                                                         pady=15, sticky='w')

    def generar_informe_pdf(self):
        nombre_empleado = self.empleados_var.get()
        nombre_empleado_limpio = nombre_empleado.strip("{}").strip()
        print(nombre_empleado_limpio)
        data_empleado = buscar_empleado_por_nombre(nombre_empleado_limpio)
        nuevo_informe = Informes(data_empleado[1],"PDF",datetime.now(),self.id_empleado )
        datos = {
            "Este es un ejemplo de informe" : "hola mundo",
            "Este es otro ejemplo de informe" : "Adios mundo"
        }
        nuevo_informe.generar_informe_pdf(datos,"prueba_informe2.pdf")
        messagebox.showinfo("Listo", "Informe generado correctamente!")


    def generar_informe_excel(self):
        pass
