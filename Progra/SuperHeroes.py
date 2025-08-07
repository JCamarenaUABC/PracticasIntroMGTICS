import sqlite3

def conectar():
    conn = sqlite3.connect("SuperHeroes.db")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def insertar_personaje(nombre, sexo, fecha, nacionalidad, origen):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO TB_personajes (Nombre, Sexo, Fecha_Nacimiento, Nacionalidad, Origen)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, sexo, fecha, nacionalidad, origen))
    conn.commit()
    conn.close()

def obtener_personajes():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM TB_personajes")
    personajes = cursor.fetchall()
    conn.close()
    return personajes

def actualizar_personaje(id_personaje, nombre, sexo, fecha, nacionalidad, origen):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE TB_personajes
        SET Nombre = ?, Sexo = ?, Fecha_Nacimiento = ?, Nacionalidad = ?, Origen = ?
        WHERE ID_Personaje = ?
    """, (nombre, sexo, fecha, nacionalidad, origen, id_personaje))
    conn.commit()
    conn.close()

def eliminar_personaje(id_personaje):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM TB_personajes WHERE ID_Personaje = ?", (id_personaje,))
    conn.commit()
    conn.close()

def menu():
    while True:
        print("\n--- MENÚ CRUD PERSONAJES ---")
        print("1. Insertar personaje")
        print("2. Ver personajes")
        print("3. Actualizar personaje")
        print("4. Eliminar personaje")
        print("5. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            sexo = input("Sexo: ")
            fecha = input("Fecha de nacimiento (YYYY-MM-DD): ")
            nacionalidad = input("Nacionalidad: ")
            origen = input("Origen: ")
            insertar_personaje(nombre, sexo, fecha, nacionalidad, origen)
            print("✅ Personaje insertado correctamente.")

        elif opcion == "2":
            personajes = obtener_personajes()
            print("\n📋 Lista de personajes:")
            for p in personajes:
                print(f"ID: {p[0]}, Nombre: {p[1]}, Sexo: {p[2]}, Fecha: {p[3]}, Nacionalidad: {p[4]}, Origen: {p[5]}")

        elif opcion == "3":
            id_personaje = int(input("ID del personaje a actualizar: "))
            nombre = input("Nuevo nombre: ")
            sexo = input("Nuevo sexo: ")
            fecha = input("Nueva fecha de nacimiento (YYYY-MM-DD): ")
            nacionalidad = input("Nueva nacionalidad: ")
            origen = input("Nuevo origen: ")
            actualizar_personaje(id_personaje, nombre, sexo, fecha, nacionalidad, origen)
            print("✅ Personaje actualizado correctamente.")

        elif opcion == "4":
            id_personaje = int(input("ID del personaje a eliminar: "))
            eliminar_personaje(id_personaje)
            print("🗑️ Personaje eliminado correctamente.")

        elif opcion == "5":
            print("👋 Saliendo del programa...")
            break

        else:
            print("❌ Opción inválida. Intenta de nuevo.")

if __name__ == "__main__":
    menu()
