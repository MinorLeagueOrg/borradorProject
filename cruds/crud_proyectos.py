from .conexion_mysql import ConexionMySQL
conexion = ConexionMySQL()

def ingresar_proyecto(nombre, descripcion, fecha_inicio):
    try:
        sql = "INSERT INTO proyectos(nombre, descripcion, fecha_inicio) VALUES (%s, %s, %s)"
        datos = (nombre, descripcion, fecha_inicio)
        conexion.cursor.execute(sql, datos)
        conexion.conexion.commit()
    except Exception as e:
        print(f"Error al ingresar el proyecto: {e}")
        conexion.conexion.rollback()

def buscar_proyecto(id):
    try:
        sql = "SELECT * FROM proyectos WHERE id = %s"
        datos = (id,)
        conexion.cursor.execute(sql, datos)
        resultado = conexion.cursor.fetchone()
        return resultado
    except Exception as e:
        print(f"Error buscando el proyecto: {e}")

def eliminar_proyecto(id):
    try:
        sql = "DELETE FROM proyectos WHERE id = %s"
        datos = (id,)
        conexion.cursor.execute(sql, datos)
        conexion.conexion.commit()
    except Exception as e:
        print(f"Error eliminar el proyecto: {e}")
        conexion.conexion.rollback()
def actualizar_proyecto(id_proyecto, nombre, descripcion, fecha_de_inicio):
    try:
        sql = "UPDATE proyectos SET nombre = %s, descripcion = %s, fecha_inicio = %s WHERE id = %s"
        datos = (nombre, descripcion,fecha_de_inicio, id_proyecto)
        conexion.cursor.execute(sql, datos)
        conexion.conexion.commit()
    except Exception as e:
        print(f"Error actualizar el proyecto: {e}")

def buscar_los_proyectos():
    try:
        sql = "SELECT * FROM proyectos"
        conexion.cursor.execute(sql)
        resultado = conexion.cursor.fetchall()
        return resultado
    except Exception as e:
        print(f"Error buscando los proyectos: {e}")


def asignar_proyecto(id_empleado, id_proyecto):
    try:
        sql = "INSERT INTO asignacion_proyectos(id_empleado, id_proyecto) VALUES (%s, %s)"
        datos = (id_empleado, id_proyecto)
        conexion.cursor.execute(sql, datos)
        conexion.conexion.commit()
    except Exception as e:
        print(f"Error al asignar el proyecto: {e}")
        conexion.conexion.rollback()
        raise TypeError("Error... el empleado ya pertenece a este proyecto.")

def desasignar_proyecto(id_asignacion):
    try:
        sql = "DELETE FROM asignacion_proyectos WHERE id = %s"
        datos = (id_asignacion,)
        conexion.cursor.execute(sql, datos)
        conexion.conexion.commit()
    except Exception as e:
        print(f"Error al desasignar el proyecto: {e}")
        conexion.conexion.rollback()

def buscar_nombre_de_proyectos():
    try:
        sql = "SELECT nombre FROM proyectos"
        conexion.cursor.execute(sql)
        resultado = conexion.cursor.fetchall()
        return resultado
    except Exception as e:
        print(f"Error buscando nombres de proyectos: {e}")

def buscar_asignaciones_proyectos(id):
    try:
        sql = ("SELECT asignacion_proyectos.id, proyectos.nombre, empleados.nombre "
               "FROM asignacion_proyectos "
               "INNER JOIN empleados ON asignacion_proyectos.id_empleado = empleados.id_empleado "
               "INNER JOIN proyectos ON asignacion_proyectos.id_proyecto = proyectos.id "
               "WHERE proyectos.id = %s")
        datos = (id,)
        conexion.cursor.execute(sql,datos)
        resultado = conexion.cursor.fetchall()
        return resultado
    except Exception as e:
        print(f"Error buscando asignaciones proyectos: {e}")


def buscar_nombre_proyectos_asignados(id_usuario):
    try:
        sql = ("SELECT proyectos.nombre FROM proyectos "
               "INNER JOIN asignacion_proyectos ON proyectos.id = asignacion_proyectos.id_proyecto "
               "WHERE asignacion_proyectos.id_empleado = %s")
        datos = (id_usuario,)
        conexion.cursor.execute(sql,datos)
        respuesta = conexion.cursor.fetchall()
        return respuesta
    except Exception as e:
        print(f"Error buscando nombres de proyectos: {e}")

def buscar_proyecto_por_nombre(nombre):
    try:
        sql = "SELECT * FROM proyectos WHERE nombre = %s"
        datos = (nombre,)
        conexion.cursor.execute(sql,datos)
        respuesta = conexion.cursor.fetchone()
        return respuesta
    except Exception as e:
        print(f"Error buscando nombres de proyectos: {e}")



