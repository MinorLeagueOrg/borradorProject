from .conexion_mysql import  ConexionMySQL

conexion = ConexionMySQL()

def buscar_datos_de_informe_por_id_empleado(id_empleado):
    try:
        sql = "SELECT registro_tiempos.fecha, registro_tiempos.descripcion, proyectos.nombre FROM registro_tiempos INNER JOIN proyectos ON registro_tiempos.id_proyecto = proyectos.id WHERE id_empleado = %s"
        datos = (id_empleado,)
        conexion.cursor.execute(sql, datos)
        return conexion.cursor.fetchall()
    except Exception as e:
        print(e)