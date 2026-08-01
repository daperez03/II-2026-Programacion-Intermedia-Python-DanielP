from Cliente import Cliente
from Administrador import Administrador

cliente = Cliente(
    "user@example.com",
    "user1",
    "password123",
    nombre="Juan",
    apellido="Perez",
    direccion="Calle 123",
    edad=30
)

admin = Administrador(
    "admin@example.com",
    "admin1",
    "adminpass",
    nombre="Admin",
    apellido="User",
    direccion="Calle Admin",
    edad=35
)

print(cliente)
print(admin)

admin.agregar_usuario(cliente)
cliente.comprar_producto("Laptop")