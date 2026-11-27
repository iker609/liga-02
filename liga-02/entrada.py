def pedir_entero(mensaje: str, minimo: int, maximo: int) -> int:
    """Pide un entero hasta que sea válido y esté en el rango"""
    while True:
        try:
            valor = int(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            print(f"TIene que estar entre:{minimo} - {maximo}")
        except ValueError:
            print("No es un número entero")