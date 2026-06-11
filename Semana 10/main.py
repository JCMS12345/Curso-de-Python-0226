import sys
import mysql.connector as mysql
from db_connect import get_connection, DB_NAME

def connect():
    return get_connection(DB_NAME)

def listar_series(limit=10):
    with connect() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                    SELECT serie_id, titulo, 'año lanzamiento', genero
                    FROM Series
                    ORDER BY serie_id
                    LIMIT %s
            """, (limit,))
            rows = cursor.fetchall()
            if not rows:
                print("No hay series")
            for r in rows:
                print(r)

def crear_serie():
    print("\n=== Crear serie ===")
    titulo = input("Ingrese tu titulo: ").strip()
    descripcion = input("Ingrese tu descripcion: ").strip()
    try:
        anio = input("Año de lanzamiento (ej.2016) ").strip()
    except ValueError:
        print("Año Invalido"); return
    genero = input("Ingrese genero: ").strip()
    with connect() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                    INSERT INTO Series (titulo, descripcion, 'año lanzamiento', genero)
                    VALUES (%s, %s, %s, %s)
            """"",(titulo, descripcion, anio, genero))
            connection.commit()
            print("Serie Creada con serie_id 🔱", cursor.lastrowid)

def actualizar_serie():
    print("\n=== Actualizar serie ===")
    try:
        serie_id = int(input("Ingrese serie id de la serie: ").strip())
    except ValueError:
        print("Serie Invalido"); return
    nuevo_titulo = input("Ingrese tu nuevo titulo: ").strip()
    nuevo_genero = input("Ingrese tu nuevo genero: ").strip()

    sets = []
    params = []

    if nuevo_titulo:
        sets.append("titulo=%s")
        params.append(nuevo_titulo)
    if nuevo_genero:
        sets.append("genero=%s")
        params.append(nuevo_genero)

    if not sets:
        print("No hay nada para actualizar")
        return

    params.append(serie_id)
    sql = f"UPDATE Series SET {', '.join(sets)} WHERE serie_id = %s"
    with connect() as connection:
        with connection.cursor() as cursor:
            cursor.execute(sql, tuple(params))
            connection.commit()
            print("Filas afectadas", cursor.rowcount)

def borrar_serie():
    print("\n=== Borrar serie ===")
    try:
        serie_id = int(input("Ingrese serie_id para borrar: ").strip())
    except ValueError:
        print("ID Invalido"); return
    with connect() as connection:
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM Series WHERE serie_id = %s",(serie_id,))
            connection.commit()
            print("Eliminadas", cursor.rowcount)

def menu():
    print("\n=== Menu NetflixDB ===")
    print("1. Listar series (top 10)")
    print("2. Crear serie")
    print("3. Actualizar serie")
    print("4. Borrar serie")
    print("5. Buscar por titulo")
    print("0. Salir")
    op = input("Ingrese su opcion: ").strip()
    if op == "1":
        listar_series(10)
    elif op == "2":
        crear_serie()
    elif op == "3":
        actualizar_serie()
    elif op == "4":
        borrar_serie()

    elif op == "0":
        print("Adios")
>
    else:
        print("Opcion invalida")

if __name__ == "__main__":
    try:
        menu()
    except mysql.Error as error:
        print("Error MySQL", error)
        sys.exit(1)




