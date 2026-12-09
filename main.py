from mascota import Mascota
from veterinaria import Veterinaria

veterinaria = Veterinaria("Amigos Peludos")

mascota1 = Mascota("Firulais", "Perro", 3)
mascota2 = Mascota("Michi", "Gato", 2)

veterinaria.registrar_mascota(mascota1)
veterinaria.registrar_mascota(mascota2)

veterinaria.mostrar_mascotas()