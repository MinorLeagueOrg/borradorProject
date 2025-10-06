from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from datetime import datetime
from typing import Optional, Any, Dict, Union
from pathlib import Path
import pandas as pd
from cruds.crud_empleado import buscar_empleado_por_usuario
from cruds.crud_departamentos import buscar_departamento



class Informes:
    def __init__(self, nombre, tipo, fecha_generacion, generado_por):
        self.nombre = nombre
        self.tipo = tipo
        self.fecha_generacion = fecha_generacion
        self.generado_por = generado_por
        self.username = None
        self.departamento = None
        self.resolver_usuario(generado_por)

    def resolver_usuario(self, generado_por: Any):
        if isinstance(self.generado_por, str):
            try:
                usuario = buscar_empleado_por_usuario(self.generado_por)
                if usuario:
                    self.nombre = usuario.get("nombre")
                    id_departamento = usuario.get("id_departamento")
                    data_departamento = buscar_departamento(id_departamento)
                    self.departamento = data_departamento.get("nombre")
            except Exception as e:
                print(e)

    def generar_informe_pdf(self, datos: Dict, ruta_salida: str):
        try:
            c = canvas.Canvas(ruta_salida, pagesize=letter)
            width, height = letter

            # encabezado
            c.setFont("Helvetica-Bold", 16)
            c.drawString(50, height - 50, f"Informe de Proyecto: {self.nombre}")

            # informacion general
            c.setFont("Helvetica", 12)
            c.drawString(50, height - 80, f"Fecha: {self.fecha_generacion.strftime('%d/%m/%Y %H:%M:%S')}")
            c.drawString(50, height - 100, f"Tipo: {self.tipo}")
            c.drawString(50, height - 120, f"Departamento: {self.departamento}")
            c.drawString(50, height - 140, f"Generado por: {self.username}")

            # contenido
            y_pos = height - 180
            for clave, valor in datos.items():
                if y_pos < 50:
                    c.showPage()
                    c.setFont("Helvetica", 12)
                    y_pos = height - 50

                c.drawString(50, y_pos, f"{clave}: {str(valor)}")
                y_pos -= 20

            c.save()
            return True
        except Exception as e:
            print(f"Error al generar el informe PDF: {e}")
            return False

    def generar_informe_excel(self, datos: Union[pd.DataFrame, Dict], ruta_salida: str) -> bool:
        try:
            if isinstance(datos, dict):
                df = pd.DataFrame([datos])
            else:
                df = datos

            # metadatos del informe
            metadata = pd.DataFrame([{
                'Nombre Proyecto': self.nombre,
                'Tipo': self.tipo,
                'Fecha:': self.fecha_generacion.strftime('%d/%m/%Y %H:%M:%S'),
                'Generado por': self.username,
                'Departamento': self.departamento
            }])

            with pd.ExcelWriter(ruta_salida) as writer:
                metadata.to_excel(writer, sheet_name='Metadata', index=False)
                df.to_excel(writer, sheet_name='Datos', index=False)

            return True
        except Exception as e:
            print(f"Error al generar el informe Excel: {e}")
            return False





