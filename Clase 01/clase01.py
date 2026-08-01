from Libro import Libro

opcion = 0
libros = {}

while opcion != 3:
    print("Menú:")
    print("1. Crear un libro")
    print("2. Mostrar información del libro")
    print("3. Salir")
    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        titulo = input("Ingrese el título del libro: ")
        autor = input("Ingrese el autor del libro: ")
        anno_publicacion = int(input("Ingrese el año de publicación del libro: "))
        libro = Libro(titulo, autor, anno_publicacion)
        libros[titulo] = libro
        print(f"Libro creado exitosamente.")
    elif opcion == 2:
        titulo = input("Ingrese el título del libro que desea mostrar: ")
        libro = libros[titulo]
        print(libro)
        
    

