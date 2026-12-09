# Programa de registro de mascotas

mascotas = []

def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }

    mascotas.append(mascota)
    print("Mascota registrada correctamente.")

def mostrar_mascotas():
    print("\n=== LISTA DE MASCOTAS ===")
    for mascota in mascotas:
        print("Nombre:", mascota["nombre"])
        print("Especie:", mascota["especie"])
        print("Edad:", mascota["edad"], "años")

registrar_mascota()
mostrar_mascotas()