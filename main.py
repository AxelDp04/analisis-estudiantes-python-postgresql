# Importación de librerías
import pandas as pd
import psycopg2

# Conexión a la base de datos PostgreSQL
conexion = psycopg2.connect(
    host="localhost",
    database="curso_sql",
    user="postgres",
    password="Axel2004",
    port="5432"
)

# Creación del cursor para ejecutar consultas
cursor = conexion.cursor()

print("\n===== DATAFRAME COMPLETO CON TODOS LOS DATOS DE LA TABLA ESTUDIANTES =====")

# Consulta SQL para obtener todos los datos
cursor.execute("SELECT * FROM estudiantes;")
datos = cursor.fetchall()

# Creación del DataFrame
df = pd.DataFrame(datos, columns=["id", "nombre", "edad", "carrera", "promedio"])

# Mostrar el DataFrame
print(df)


#Consulta 1: Estudiantes con alto rendimiento (promedio >= 90)
print("\n===== Consulta 1: Estudiantes con alto rendimiento (promedio >= 90) =====")

cursor.execute("SELECT * FROM estudiantes WHERE promedio >= 90;")
datos_top = cursor.fetchall()

df_top = pd.DataFrame(datos_top, columns=["id", "nombre", "edad", "carrera", "promedio"])
print(df_top)


# Consulta 2: Promedio por carrera
print("\n===== Consulta 2: Promedio por carrera =====")

cursor.execute("SELECT carrera, AVG(promedio) FROM estudiantes GROUP BY carrera;")
datos_promedio = cursor.fetchall()

df_promedio = pd.DataFrame(datos_promedio, columns=["carrera", "promedio"])
print(df_promedio)


# Consulta 3: Cantidad de estudiantes por carrera
print("\n===== Consulta 3: Cantidad de estudiantes por carrera =====")

cursor.execute("SELECT carrera, COUNT(*) FROM estudiantes GROUP BY carrera;")
datos_cantidad = cursor.fetchall()

df_cantidad = pd.DataFrame(datos_cantidad, columns=["carrera", "cantidad"])

print(df_cantidad)


cursor.close()
conexion.close()