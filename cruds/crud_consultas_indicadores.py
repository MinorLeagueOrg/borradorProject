from .conexion_mysql import ConexionMySQL

conexion = ConexionMySQL()


def insertar_consulta_indicador(fecha, tipo_indicador, consultado_por, valor):
    try:
        sql = "INSERT INTO consultas_indicadores(fecha, tipo_indicador, consultado_por, valor) VALUES (%s, %s, %s, %s)"
        datos = (fecha, tipo_indicador, consultado_por, valor)
        conexion.cursor.execute(sql, datos)
        conexion.conexion.commit()
    except Exception as error:
        print(error)


def buscar_todas_las_consultas():
    try:
        sql = ("SELECT  ci.id, ci.fecha, ci.tipo_indicador, e.nombre, ci.valor, ci.fecha_consulta "
               "FROM consultas_indicadores as ci "
               "INNER JOIN empleados as e "
               "ON e.id_empleado = ci.consultado_por")
        conexion.cursor.execute(sql)
        return conexion.cursor.fetchall()
    except Exception as error:
        print(error)