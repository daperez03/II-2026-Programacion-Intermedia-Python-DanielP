from Usuario import Usuario

class Administrador(Usuario):
    def __init__(
        self,
        correo, 
        username, 
        password,
        nombre=None,
        apellido=None,
        direccion=None,
        edad=None
    ):
        super().__init__(
            correo, 
            username, 
            password, 
            nombre, 
            apellido, 
            direccion, 
            edad
        )
        self.usuarios = []

    def agregar_usuario(self, usuario):
        self.usuarios.append(usuario)
        print(f"Usuario agregado al administrador: {usuario.username}")

    def eliminar_usuario(self, usuario):
        if usuario in self.usuarios:
            self.usuarios.remove(usuario)