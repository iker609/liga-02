"""Módulo con los cálculos de toda una temporada de la liga."""

from calculos.puntuacion import VICTORIA, puntos_partida, resultado_partida


def contar(resultados: list[str], buscado: str) -> int:
    """Cuenta cuántas veces aparece un resultado en la lista.

    Devuelve el número de apariciones de buscado en resultados.
    """
    total = 0
    for resultado in resultados:
        if resultado == buscado:
            total += 1
    return total


def resultados_temporada(favor: list[int], contra: list[int]) -> list[str]:
    """Calcula la lista de resultados de cada jornada a partir de los goles.

    Devuelve una lista con "V", "E" o "D" para cada jornada.
    Lanza ValueError si las listas tienen distinta longitud o algún gol es negativo.
    """
    if len(favor) != len(contra):
        raise ValueError("Las listas de goles deben tener la misma longitud")

    resultados: list[str] = []
    for i in range(len(favor)):
        resultados.append(resultado_partida(favor[i], contra[i]))
    return resultados


def puntos_iterativa(resultados: list[str]) -> int:
    """Calcula los puntos totales de la temporada usando un bucle.

    Devuelve la suma de los puntos de todas las jornadas.
    Lanza ValueError si algún resultado no es válido.
    """
    total = 0
    for resultado in resultados:
        total += puntos_partida(resultado)
    return total


def puntos_recursiva(resultados: list[str], desde: int = 0) -> int:
    """Calcula los puntos totales de la temporada de forma recursiva.

    Suma los puntos desde la posición indicada hasta el final de la lista.
    Devuelve la suma de puntos, o 0 si desde alcanza el final de la lista.
    Lanza ValueError si algún resultado no es válido.
    """
    if desde >= len(resultados):
        return 0
    return puntos_partida(resultados[desde]) + puntos_recursiva(resultados, desde + 1)


def racha_victorias(resultados: list[str]) -> int:
    """Calcula la racha más larga de victorias seguidas en la temporada.

    Devuelve el número máximo de victorias consecutivas.
    """
    racha_actual = 0
    mejor_racha = 0

    for resultado in resultados:
        if resultado == VICTORIA:
            racha_actual += 1
            if racha_actual > mejor_racha:
                mejor_racha = racha_actual
        else:
            racha_actual = 0

    return mejor_racha


def con_victorias(resultados: list[str], jornadas: int) -> list[str]:
    """Devuelve una lista nueva con victorias añadidas al final.

    No modifica la lista original que recibe como parámetro.
    Lanza ValueError si el número de jornadas es negativo.
    """
    if jornadas < 0:
        raise ValueError("El número de jornadas a simular no puede ser negativo")

    for _ in range(jornadas):
        resultados = resultados + [VICTORIA]
    return resultados


if __name__ == "__main__":
    assert contar(["V", "D", "V"], "V") == 2
    assert resultados_temporada([3, 1, 2], [1, 1, 4]) == ["V", "E", "D"]
    assert puntos_iterativa(["V", "E", "D", "V"]) == 7
    assert puntos_recursiva(["V", "E", "D", "V"]) == 7
    assert racha_victorias(["V", "V", "D", "V", "V", "V"]) == 3

    original = ["D"]
    assert con_victorias(original, 2) == ["D", "V", "V"]
    assert original == ["D"]

    print("Valores de control de temporada.py correctos")
