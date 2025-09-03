class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        # titulo y autor como tupla inmutable
        self.titulo_autor = (titulo, autor)
        self.categoria = categoria
        self.isbn = isbn

    @property
    def titulo(self):
        return self.titulo_autor[0]

    @property
    def autor(self):
        return self.titulo_autor[1]

    def __str__(self):
        return f"ISBN: {self.isbn}, Título: {self.titulo}, Autor: {self.autor}, Categoría: {self.categoria}"


class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.libros_prestados = []  # lista de objetos Libro

    def prestar_libro(self, libro):
        self.libros_prestados.append(libro)

    def devolver_libro(self, isbn):
        for libro in self.libros_prestados:
            if libro.isbn == isbn:
                self.libros_prestados.remove(libro)
                return libro
        return None

    def listar_libros_prestados(self):
        if not self.libros_prestados:
            print(f"El usuario {self.nombre} no tiene libros prestados.")
        else:
            print(f"Libros prestados a {self.nombre}:")
            for libro in self.libros_prestados:
                print(f"  - {libro}")

    def __str__(self):
        return f"Usuario: {self.nombre}, ID: {self.id_usuario}"


class Biblioteca:
    def __init__(self):
        self.libros = {}  # diccionario ISBN -> Libro
        self.usuarios = {}  # diccionario ID -> Usuario
        self.ids_usuarios = set()  # conjunto para IDs únicos

    # Añadir libro
    def añadir_libro(self, libro):
        if libro.isbn in self.libros:
            print(f"El libro con ISBN {libro.isbn} ya existe en la biblioteca.")
        else:
            self.libros[libro.isbn] = libro
            print(f"Libro '{libro.titulo}' añadido.")

    # Quitar libro
    def quitar_libro(self, isbn):
        if isbn in self.libros:
            del self.libros[isbn]
            print(f"Libro con ISBN {isbn} eliminado.")
        else:
            print(f"No existe libro con ISBN {isbn}.")

    # Registrar usuario
    def registrar_usuario(self, usuario):
        if usuario.id_usuario in self.ids_usuarios:
            print(f"El ID de usuario {usuario.id_usuario} ya está registrado.")
        else:
            self.usuarios[usuario.id_usuario] = usuario
            self.ids_usuarios.add(usuario.id_usuario)
            print(f"Usuario '{usuario.nombre}' registrado.")

    # Dar de baja usuario
    def dar_baja_usuario(self, id_usuario):
        if id_usuario in self.ids_usuarios:
            usuario = self.usuarios[id_usuario]
            if usuario.libros_prestados:
                print(f"El usuario tiene libros prestados y no puede ser dado de baja.")
                return
            del self.usuarios[id_usuario]
            self.ids_usuarios.remove(id_usuario)
            print(f"Usuario con ID {id_usuario} dado de baja.")
        else:
            print(f"No existe usuario con ID {id_usuario}.")

    # Prestar libro
    def prestar_libro(self, id_usuario, isbn):
        if id_usuario not in self.ids_usuarios:
            print(f"Usuario con ID {id_usuario} no registrado.")
            return
        if isbn not in self.libros:
            print(f"Libro con ISBN {isbn} no disponible.")
            return

        usuario = self.usuarios[id_usuario]
        libro = self.libros[isbn]

        # Verificar si el libro ya está prestado a alguien
        for u in self.usuarios.values():
            if any(l.isbn == isbn for l in u.libros_prestados):
                print(f"El libro '{libro.titulo}' ya está prestado.")
                return

        usuario.prestar_libro(libro)
        print(f"Libro '{libro.titulo}' prestado a {usuario.nombre}.")

    # Devolver libro
    def devolver_libro(self, id_usuario, isbn):
        if id_usuario not in self.ids_usuarios:
            print(f"Usuario con ID {id_usuario} no registrado.")
            return

        usuario = self.usuarios[id_usuario]
        libro = usuario.devolver_libro(isbn)
        if libro:
            print(f"Libro '{libro.titulo}' devuelto por {usuario.nombre}.")
        else:
            print(f"El usuario no tiene prestado el libro con ISBN {isbn}.")

    # Buscar libros por título, autor o categoría
    def buscar_libros(self, criterio, valor):
        valor = valor.lower()
        encontrados = []
        if criterio == "titulo":
            encontrados = [libro for libro in self.libros.values() if valor in libro.titulo.lower()]
        elif criterio == "autor":
            encontrados = [libro for libro in self.libros.values() if valor in libro.autor.lower()]
        elif criterio == "categoria":
            encontrados = [libro for libro in self.libros.values() if valor in libro.categoria.lower()]
        else:
            print("Criterio de búsqueda inválido. Use 'titulo', 'autor' o 'categoria'.")
            return

        if encontrados:
            print(f"Libros encontrados por {criterio} '{valor}':")
            for libro in encontrados:
                print(f"  - {libro}")
        else:
            print(f"No se encontraron libros por {criterio} '{valor}'.")

    # Listar libros prestados a un usuario
    def listar_libros_prestados_usuario(self, id_usuario):
        if id_usuario not in self.ids_usuarios:
            print(f"Usuario con ID {id_usuario} no registrado.")
            return
        usuario = self.usuarios[id_usuario]
        usuario.listar_libros_prestados()


# Ejemplo de uso
if __name__ == "__main__":
    biblioteca = Biblioteca()

    # Añadir libros
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", "Novela", "978-3-16-148410-0")
    libro2 = Libro("El principito", "Antoine de Saint-Exupéry", "Infantil", "978-0-14-312970-9")
    biblioteca.añadir_libro(libro1)
    biblioteca.añadir_libro(libro2)

    # Registrar usuarios
    usuario1 = Usuario("Ana Pérez", "U001")
    usuario2 = Usuario("Luis Gómez", "U002")
    biblioteca.registrar_usuario(usuario1)
    biblioteca.registrar_usuario(usuario2)

    # Prestar libro
    biblioteca.prestar_libro("U001", "978-3-16-148410-0")

    # Listar libros prestados a Ana
    biblioteca.listar_libros_prestados_usuario("U001")

    # Buscar libros por autor
    biblioteca.buscar_libros("autor", "Gabriel")

    # Devolver libro
    biblioteca.devolver_libro("U001", "978-3-16-148410-0")

    # Dar de baja usuario (solo si no tiene libros prestados)
    biblioteca.dar_baja_usuario("U001")

def menu():
    biblioteca = Biblioteca()

    while True:
        print("\n--- Menú Biblioteca Digital ---")
        print("1. Añadir libro")
        print("2. Quitar libro")
        print("3. Registrar usuario")
        print("4. Dar de baja usuario")
        print("5. Prestar libro")
        print("6. Devolver libro")
        print("7. Buscar libros")
        print("8. Listar libros prestados a un usuario")
        print("9. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == '1':
            titulo = input("Ingrese título del libro: ").strip()
            autor = input("Ingrese autor del libro: ").strip()
            categoria = input("Ingrese categoría del libro: ").strip()
            isbn = input("Ingrese ISBN del libro: ").strip()
            libro = Libro(titulo, autor, categoria, isbn)
            biblioteca.añadir_libro(libro)

        elif opcion == '2':
            isbn = input("Ingrese ISBN del libro a quitar: ").strip()
            biblioteca.quitar_libro(isbn)

        elif opcion == '3':
            nombre = input("Ingrese nombre del usuario: ").strip()
            id_usuario = input("Ingrese ID único del usuario: ").strip()
            usuario = Usuario(nombre, id_usuario)
            biblioteca.registrar_usuario(usuario)

        elif opcion == '4':
            id_usuario = input("Ingrese ID del usuario a dar de baja: ").strip()
            biblioteca.dar_baja_usuario(id_usuario)

        elif opcion == '5':
            id_usuario = input("Ingrese ID del usuario: ").strip()
            isbn = input("Ingrese ISBN del libro a prestar: ").strip()
            biblioteca.prestar_libro(id_usuario, isbn)

        elif opcion == '6':
            id_usuario = input("Ingrese ID del usuario: ").strip()
            isbn = input("Ingrese ISBN del libro a devolver: ").strip()
            biblioteca.devolver_libro(id_usuario, isbn)

        elif opcion == '7':
            print("Buscar por: titulo, autor, categoria")
            criterio = input("Ingrese criterio de búsqueda: ").strip().lower()
            valor = input("Ingrese valor a buscar: ").strip()
            biblioteca.buscar_libros(criterio, valor)

        elif opcion == '8':
            id_usuario = input("Ingrese ID del usuario: ").strip()
            biblioteca.listar_libros_prestados_usuario(id_usuario)

        elif opcion == '9':
            print("Saliendo del sistema. ¡Hasta luego!")
            break

        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    menu()
