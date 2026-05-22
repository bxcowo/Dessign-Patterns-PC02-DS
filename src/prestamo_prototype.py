import copy
from datetime import datetime, timedelta

class RegistroPrestamo:
    def __init__(self, tipo_prestamo, duracion_dias, max_renovaciones, multa_diaria, renovable):
        self.tipo_prestamo = tipo_prestamo
        self.duracion_dias = duracion_dias
        self.max_renovaciones = max_renovaciones
        self.multa_diaria = multa_diaria
        self.renovable = renovable

        self.id_miembro = None
        self.id_item = None
        self.fecha_inicio = None
        self.fecha_vencimiento = None

    def clone(self):
        return copy.deepcopy(self)

    def para_miembro(self, id_miembro, id_item):
        self.id_miembro = id_miembro
        self.id_item = id_item
        self.fecha_inicio = datetime.now()
        self.fecha_vencimiento = self.fecha_inicio + timedelta(days=self.duracion_dias)
        return self

    def report(self):
        vencimiento = self.fecha_vencimiento.strftime('%Y-%m-%d') if self.fecha_vencimiento else "N/A"
        print(f"""
    -> Prestamo({self.tipo_prestamo}):
        - Miembro={self.id_miembro}
        - Item={self.id_item}
        - Vencimiento={vencimiento}
        - Renovable={self.renovable})
    """)


class RepositoryPrototiposPrestamo:

    def __init__(self):
        self._prototipos = {}
        self._inicializar_prototipos()

    def _inicializar_prototipos(self):
        self._prototipos["ESTANDAR"] = RegistroPrestamo("ESTANDAR", 14, 1, 0.50, True)
        self._prototipos["INVESTIGADOR"] = RegistroPrestamo("INVESTIGADOR", 30, 2, 0.25, True)
        self._prototipos["SALA"] = RegistroPrestamo("SALA", 1, 0, 1.00, False)
        self._prototipos["PREMIUM"] = RegistroPrestamo("PREMIUM", 21, 3, 0.10, True)

    def obtener(self, tipo):
        prototipo = self._prototipos.get(tipo.upper())
        if not prototipo:
            raise ValueError(f"No existe un prototipo de préstamo para el tipo: {tipo}")
        return prototipo.clone()


class ServicioPrestamo:
    def __init__(self, registro):
        self.registro = registro

    def emitir_prestamo(self, id_miembro, id_item, tipo_membresia):
        nuevo_prestamo = self.registro.obtener(tipo_membresia).para_miembro(id_miembro, id_item)
        return nuevo_prestamo
