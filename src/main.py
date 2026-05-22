from libro_builder import Libro
from prestamo_prototype import RepositoryPrototiposPrestamo, ServicioPrestamo

def demostracion_builder():
    print("Demostración de casos de uso del patrón builder de Libro.")

    # Ejemplo de creación completa
    libro1 = (Libro.Builder("123-4-56", "Libro Ejemplo")
              .add_autor("Aaron Flores")
              .add_genero("Programación")
              .add_paginas(1234)
              .add_idioma("Español")
              .build())
    libro1.report()

    # Ejemplo de creación con valores por defecto
    libro2 = Libro.Builder("123-456", "Libro Predeterminado").build()
    libro2.report()

    # Ejemplo de falla (debería fallar)
    try:
        Libro.Builder("000-000", "").build()
    except ValueError as e:
        print(f"Error esperado de validación: {e}\n")


def demostracion_prototype():
    print("Demostración de casos de uso del patrón prototype en préstamos.")

    # Inicializar el registro y el servicio
    registro = RepositoryPrototiposPrestamo()
    servicio = ServicioPrestamo(registro)

    # Emitir diferentes tipos de préstamos basados en prototipos
    prestamo1 = servicio.emitir_prestamo("M-001", "LIB-88", "ESTANDAR")
    prestamo2 = servicio.emitir_prestamo("M-002", "LIB-99", "INVESTIGADOR")
    prestamo3 = servicio.emitir_prestamo("M-003", "LIB-10", "SALA")

    prestamo1.report()
    prestamo2.report()
    prestamo3.report()

    # Verificación de independencia (IDs de memoria diferentes)
    otro_estandar = servicio.emitir_prestamo("M-004", "LIB-22", "ESTANDAR")
    print("\nVerificando independencia de clones (ESTANDAR):")
    print(f"ID Prestamo 1: {id(prestamo1)}")
    print(f"ID Prestamo 4: {id(otro_estandar)}")

    if id(prestamo1) != id(otro_estandar):
        print("Éxito: Los objetos son instancias independientes en memoria.")
    else:
        print("Error: Los objetos comparten la misma dirección de memoria.")

if __name__ == "__main__":
    demostracion_builder()
    demostracion_prototype()
