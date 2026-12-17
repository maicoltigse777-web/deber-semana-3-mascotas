from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

restaurante = Restaurante("Mi Restaurante")

producto1 = Producto("Hamburguesa", 5.00, "Comida")
producto2 = Producto("Pizza", 8.00, "Comida")

cliente1 = Cliente("Juan", "0991234567")
cliente2 = Cliente("Pedro", "0987654321")

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

restaurante.mostrar_productos()
restaurante.mostrar_clientes()