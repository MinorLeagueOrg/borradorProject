from cruds.crud_departamentos import buscar_departamento, asignar_gerente_a_departamento, ingresar_departamento, editar_departamento
from cruds.crud_empleado import buscar_empleado_por_nombre
class Departamentos:

    def __init__(self, nombre, descripcion, gerente):
        self.nombre = nombre
        self.descripcion = descripcion
        self.gerente = gerente
        print(self.nombre, self.descripcion)


    def obtener_id_departamento(self):
        departamento_a_buscar = buscar_departamento(self.nombre)
        if departamento_a_buscar:

            id_departamento = departamento_a_buscar[0]
            return id_departamento
        else:
            return

    def asignar_departamento(self, id_departamento, id_empleado):
        try:
            asignar_gerente_a_departamento(id_departamento, id_empleado)
        except Exception as e:
            print(f"Error al asignar de departamento: {e}")
    def crear_departamento(self):
        try:
            empleado = buscar_empleado_por_nombre(self.gerente)
            id_empleado = empleado[0]


            ingresar_departamento(self.nombre, self.descripcion, id_empleado)
        except Exception as e:
            print(f"Error al crear de departamento: {e}")

    def editar_departamentos(self):
        try:
            empleado = buscar_empleado_por_nombre(self.gerente)
            id_empleado = empleado[0]
            id_departamento = self.obtener_id_departamento()
            editar_departamento(self.nombre, self.descripcion, id_empleado, id_departamento)
        except Exception as e:
            print(f"Error al editar de departamento: {e}")















