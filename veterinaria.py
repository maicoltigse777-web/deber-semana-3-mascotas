from mascota import Mascota

class Veterinaria:
    def __init__(self, nombre):
        self.nombre = nombre
        self.mascotas = []

    def registrar_mascota(self, mascota):
        self.mascotas.append(mascota)
        print("Mascota registrada correctamente.")

    def mostrar_mascotas(self):
        print("\n=== VETERINARIA:", self.nombre, "===")
        for mascota in self.mascotas:
            mascota.mostrar_datos()
            