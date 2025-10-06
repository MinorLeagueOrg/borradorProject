from .conexion_mysql import ConexionMySQL
conexion = ConexionMySQL()

def ingresar_empleado(nombre, direccion, numeroTel, correo, salario, id_rol, id_departamento, id_usuario, usuario, contrasena):
    try:
        sql = ("INSERT INTO empleados(nombre, direccion, telefono, email, salario, id_rol, id_departamento, "
               "id_usuario, usuario, contrasena) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)")
        datos = (nombre, direccion, numeroTel, correo, salario, id_rol,id_departamento, id_usuario, usuario, contrasena)
        conexion.cursor.execute(sql, datos)
        conexion.conexion.commit()
    except Exception as e:
        print(f"Error al insertar el empleado: {e}")
        conexion.conexion.rollback()
        return TypeError

def editar_empleado( nombre, direccion, numeroTel, correo, salario, id_rol, id_departamento, id):
    try:
        sql = ("UPDATE empleados SET nombre = %s, "
               "direccion = %s, "
               "telefono = %s, "
               "email = %s, "
               "salario = %s, "
               "id_rol = %s, "
               "id_departamento = %s "
               "WHERE id_empleado = %s")
        datos = (nombre, direccion, numeroTel, correo, salario, id_rol, id_departamento, id)
        print(datos)
        conexion.cursor.execute(sql, datos)
        conexion.conexion.commit()
    except Exception as e:
        print(f"Error al actualizar el empleado: {e}")
        conexion.conexion.rollback()

def buscar_empleado(id_empleado):
    try:
        sql = "SELECT * FROM empleados WHERE id_empleado = %s"
        datos = (id_empleado,)
        conexion.cursor.execute(sql, datos)
        resultado = conexion.cursor.fetchone()
        return resultado
    except Exception as e:
        print(f"Error al buscar el empleado: {e}")

def buscar_empleado_por_usuario(usuario):
    try:
        sql = "SELECT * FROM empleados WHERE usuario = %s"
        datos = (usuario,)
        conexion.cursor.execute(sql, datos)
        resultado = conexion.cursor.fetchone()
        return resultado
    except Exception as e:
        print(f"Error al buscar el empleado: {e}")

def buscar_informacion_de_los_empleados():
    try:
        sql = "SELECT empleados.id_empleado, empleados.nombre, rol.nombre, departamentos.nombre, empleados.email FROM empleados INNER JOIN rol ON empleados.id_rol = rol.id INNER JOIN departamentos ON empleados.id_departamento = departamentos.id_depto "

        conexion.cursor.execute(sql)
        resultado = conexion.cursor.fetchall()
        return resultado
    except Exception as e:
      print(f"Error al buscar los empleados: {e}")

def eliminar_empleado(id):
    try:
        sql = "DELETE FROM empleados WHERE id_empleado = %s"
        datos = (id,)
        conexion.cursor.execute(sql, id)
        conexion.conexion.commit()
    except Exception as e:
        print(f"Error al eliminar el empleado: {e}")
        conexion.conexion.rollback()


def buscar_todos_los_nombres_de_empleados():
    try:
        sql = "SELECT nombre FROM empleados"
        conexion.cursor.execute(sql)
        resultado = conexion.cursor.fetchall()
        return resultado
    except Exception as e:
        print(f"Error al buscar todos los nombres: {e}")
        conexion.conexion.rollback()

def buscar_empleado_por_nombre(nombre):
    try:
        sql = "SELECT * FROM empleados WHERE nombre = %s"
        datos = (nombre,)
        conexion.cursor.execute(sql, datos)
        resultado = conexion.cursor.fetchone()
        return resultado
    except Exception as e:
        print(f"Error al buscar el empleado: {e}")
        conexion.conexion.rollback()

def buscar_todos_los_empleados():
    try:
        sql = "SELECT * FROM empleados"
        conexion.cursor.execute(sql)
        resultado = conexion.cursor.fetchall()
        return resultado
    except Exception as e:
        print(f"Error al buscar todos los empleados: {e}")


