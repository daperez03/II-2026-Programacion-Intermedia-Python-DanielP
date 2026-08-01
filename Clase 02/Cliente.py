from Usuario import Usuario

class Cliente(Usuario):

    def comprar_producto(self, producto):
        print(f"{self.username} ha comprado el producto: {producto}")