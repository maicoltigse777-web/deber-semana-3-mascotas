class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_datos(self):
        print("\n=== DATOS DE LA MASCOTA ===")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")


mascota1 = Mascota("Firulais", "Perro", 3)
mascota1.mostrar_datos()