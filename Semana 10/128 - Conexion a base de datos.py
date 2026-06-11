import mysql.connector

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
)

if conexion.is_connected():
    print("Conexion establecida a MySQL 🔰")

conexion.close()
print("Conexion Cerrada 💢")



