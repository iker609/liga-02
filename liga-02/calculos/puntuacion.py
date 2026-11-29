from typing import Final
import math
#Constantes para poder calcular las puntuaciones
VICTORIA: Final[str] = "V"
EMPATE: Final[str] = "E"
DERROTA: Final[str] = "D"
PUNTOS_VICTORIA: Final[int] = 3
PUNTOS_EMPATE: Final[int] = 1
PUNTOS_DERROTA: Final[int] = 0

def resultado_partida(favor: int, contra: int) -> str:
    """Compara los goles a favor y en contra, con esto se sabe quien ha ganado el partido"""
    if favor < 0 or contra < 0:
        raise ValueError('Los goles a favor o en contra no puede ser negativo')
    if favor > contra:
        return VICTORIA
    elif favor == contra:
        return EMPATE
    else:
        return DERROTA

def puntos_partida(resultado: str) -> int:
    """DEvuelve los puntos por partida"""
    if resultado == VICTORIA:
        return PUNTOS_VICTORIA
    elif resultado == EMPATE:
        return PUNTOS_EMPATE
    elif resultado == DERROTA:
        return PUNTOS_DERROTA
    else:
        raise ValueError('REsultado no válido')

def porcentaje(parte: int, total: int) -> float:
    """DEvuelve que porcentaje es parte del total"""
    if total <= 0:
        raise ValueError('El total debe ser mayor que 0')
    return round((parte / total) * 100, 1)

def victorias_necesarias(puntos: int, objetivo: int) -> int:
    """DEvuelve cuantas victorias faltan para el objetivo, si es 0 ya ha llegado"""
    faltanVictorias = objetivo - puntos
    if faltanVictorias <= 0:
        return 0
    return math.ceil(faltanVictorias/ PUNTOS_VICTORIA)

if __name__ == "__main__":
    assert resultado_partida(3,1) == "V"
    try:
        resultado_partida(-1,0)
    except ValueError:
        pass
    assert puntos_partida("E") == 1
    assert porcentaje(1, 3) == 33.3
    assert victorias_necesarias(21, 31) == 4
    assert victorias_necesarias(30, 30) == 0
    print("VAloreS de control de puntuacion.py correctos")