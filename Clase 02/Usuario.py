class Usuario:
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
        self.correo = correo
        self.username = username
        self.password = password
        self.nombre = nombre
        self.apellido = apellido
        self.direccion = direccion
        self.edad = edad

    def __str__(self):
        return f"Hola, mi username es {self.username}"