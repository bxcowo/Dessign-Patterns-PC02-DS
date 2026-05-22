class Libro:
    def __init__(self, builder):
        self._isbn = builder.isbn
        self._titulo = builder.titulo
        self._autor = builder.autor
        self._genero = builder.genero
        self._idioma = builder.idioma
        self._edicion = builder.edicion
        self._paginas = builder.paginas
        self._disponible = builder.disponible

    @property
    def isbn(self): return self._isbn

    @property
    def titulo(self): return self._titulo

    @property
    def autor(self): return self._autor

    @property
    def genero(self): return self._genero

    @property
    def idioma(self): return self._idioma

    @property
    def edicion(self): return self._edicion

    @property
    def paginas(self): return self._paginas

    @property
    def disponible(self): return self._disponible

    def report(self):
        print(f"""
    -> Libro (ISBN='{self._isbn}')
    -> Título = '{self._autor}'
    -> Autor = '{self._autor}'
    -> Género = '{self._genero}'
    -> Páginas = '{self._paginas}'
    -> Idioma = '{self._idioma}'
    -> Edición = '{self._edicion}'
    -> Disponibilidad = '{self._disponible}'
            """)

    class Builder:
        def __init__(self, isbn, titulo):
            if not isbn or not titulo:
                raise ValueError("El ISBN y el título son campos obligatorios.")

            # Campos obligatorios
            self.isbn = isbn
            self.titulo = titulo

            # Campos opcionales con valores por defecto
            self.autor = "Desconocido"
            self.genero = "General"
            self.idioma = "Español"
            self.edicion = "1ra"
            self.paginas = 0
            self.disponible = True

        def add_autor(self, autor):
            self.autor = autor
            return self

        def add_genero(self, genero):
            self.genero = genero
            return self

        def add_idioma(self, idioma):
            self.idioma = idioma
            return self

        def add_edicion(self, edicion):
            self.edicion = edicion
            return self

        def add_paginas(self, paginas):
            self.paginas = paginas
            return self

        def add_disponibilidad(self, disponible):
            self.disponible = disponible
            return self

        def build(self): return Libro(self)
