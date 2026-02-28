class IntervalIncorrectError(Exception):
    def __init__(self, a: float, b: float) -> None:
        super().__init__(f"Error en el ingreso de datos de intervalo [{a}: {b}]")
