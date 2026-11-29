from typing import Final
from calculos.puntuacion import porcentaje, puntos_partida, victorias_necesarias
from calculos.temporada import (
    con_victorias,
    contar,
    puntos_iterativa,
    puntos_recursiva,
    racha_victorias,
    resultados_temporada,
)
from entrada import pedir_entero
import sys

CODIGO_EQUIPO: Final[str] = "LIGA-02"
NOMBRE_EQUIPO: Final[str] = "Halcones del Levante"
GOLES_FAVOR: Final[list[int]] = [1,1,2,5,4,0,4,5,2,3,3,4]
GOLES_CONTRA: Final[list[int]] = [0,3,2,2,2,3,4,1,1,3,3,0]
OBJETIVO_PUNTOS: Final[int]= 32

VERSION: Final[str] = '1.0.0'
AUTORES: list[str] = ['Iker', 'David']
MIN_OPCION: Final[int] = 1
MAX_OPCION: Final[int] = 6
MIN_TEMPORADAS: Final[int] = 1
MAX_TEMPORADAS: Final[int] = 500
MIN_JORNADAS_SIM: Final[int] = 1
MAX_JORNADAS_SIM: Final[int] = 20

def registrar(historial:list[str], entrada:str) -> None:
    """Añade la entradda al final de la lista del historial"""
    historial.append(entrada)

def opcion1(resultados: list[str], historial: list[str]) -> None:
    """REsumen de la temporada"""
    total_jornadas = len(resultados)
    victorias = contar(resultados, "V")
    empates = contar(resultados, "E")
    derrotas = contar(resultados, "D")
    puntos_totales = sum(puntos_partida(r) for r in resultados)

    print("---JORNADAS TOTALES---")
    print(f"Jornadas totales: {total_jornadas}")
    print("----VICTORIAS----")
    print(f"Total de victorias:{victorias}")
    print(f"Porcentaje total de victorias:({porcentaje(victorias, total_jornadas)}%)")
    print("----EMPATES----")
    print(f"Total de empates:{empates}")
    print(f"Porcentaje total de empates:({porcentaje(empates, total_jornadas)}%)")
    print("----DERROTAS----")
    print(f"Total de derrotas:{derrotas}")
    print(f"Porcentaje total de derrotas:({porcentaje(derrotas, total_jornadas)}%)")
    print("---TOTAL DE PUNTOS EN LIGA---")
    print(f"Total: {puntos_totales}")

    registrar(historial, f"Resumen: {puntos_totales} puntos")

def opcion2(resultados: list[str],historial: list[str], goles_favor:list[int], goles_contra:list[int]) -> None:
    """DEsglose jornada a jornada"""
    print("---JORNADA A JORNADDA")
    puntos_acumulados = 0

    for i, res in enumerate(resultados):
        puntos_acumulados += puntos_partida(res)
        print(f"Jornada: {i+1} | Marcador: {goles_favor[i]}-{goles_contra[i]}|Resultado:{res}|Puntos:{puntos_acumulados}")
        
    racha = racha_victorias(resultados)
    print(f"Racha más larga de victorias seguidas:{racha}")   
    registrar(historial,f"Jornada a jornada: racha de {racha}")   

def opcion5(historial: list[str]) -> None:
    """Muestra el historial de opociones usadas durante la sesión"""
    if not historial:
        print("Todavía no hay nada en el historial")
    else:
        for i, entrada in enumerate(historial, 1):
            print(f"{i}-{entrada}")  


def opcion3(resultados: list[str], historial: list[str]) -> None:
    """Compara el calculo iterativo y el recursivo repitiendo la temporada."""
    temporadas = pedir_entero(
        f"Temporadas ({MIN_TEMPORADAS}-{MAX_TEMPORADAS}): ",
        MIN_TEMPORADAS,
        MAX_TEMPORADAS,
    )

    lista_repetida: list[str] = []
    for _ in range(temporadas):
        for res in resultados:
            lista_repetida.append(res)

    print(f"Partidas en total: {len(lista_repetida)}")
    print(f"Iterativa: {puntos_iterativa(lista_repetida)} puntos")

    try:
        puntos_rec = puntos_recursiva(lista_repetida)
        print(f"Recursiva: {puntos_rec} puntos")
    except RecursionError:
        print("Recursiva: no llega, demasiadas llamadas (RecursionError)")

    registrar(historial, f"Comparación con {temporadas} temporadas")


def opcion4(resultados: list[str], historial: list[str]) -> None:
    """Simula las proximas jornadas ganadas sin modificar la temporada real."""
    puntos_actuales = puntos_iterativa(resultados)
    faltan = victorias_necesarias(puntos_actuales, OBJETIVO_PUNTOS)

    print(f"Puntos actuales: {puntos_actuales} · objetivo: {OBJETIVO_PUNTOS}")
    print(f"Victorias necesarias para el objetivo: {faltan}")

    jornadas = pedir_entero(
        f"Jornadas que se simulan ({MIN_JORNADAS_SIM}-{MAX_JORNADAS_SIM}): ",
        MIN_JORNADAS_SIM,
        MAX_JORNADAS_SIM,
    )

    simulada = con_victorias(resultados, jornadas)
    puntos_simulados = puntos_iterativa(simulada)

    print(f"Ganando las {jornadas} próximas: {puntos_simulados} puntos en {len(simulada)} jornadas")
    if puntos_simulados >= OBJETIVO_PUNTOS:
        print("Así se alcanza el objetivo")
    else:
        print("Todavía no se alcanza el objetivo")
    print(f"La temporada real sigue con {len(resultados)} jornadas")

    registrar(historial, f"Simulación de {jornadas} victorias: {puntos_simulados}")


def mostrar_menu() -> None:
    print(f"---GESTOR DE TEMPORADA {VERSION}-{AUTORES}---")
    print(f"{CODIGO_EQUIPO}-{NOMBRE_EQUIPO}")
    print('1.Resumen de la temporada')
    print('2.Jornada a jornada')
    print('3.Comparar el cálculo iterativo y el recursivo')
    print('4.Simular las próximas jornadas')
    print('5.Historial de la sesión')
    print('6.Salir')

def main() -> None:
    try:
        resultados = resultados_temporada(GOLES_FAVOR, GOLES_CONTRA)
        historial: list[str] = []

        while True:
            mostrar_menu()
            opcion = pedir_entero("Opcion: ", MIN_OPCION, MAX_OPCION)

            match opcion:
                case 1:
                    opcion1(resultados, historial)
                case 2:
                    opcion2(resultados, historial, GOLES_FAVOR, GOLES_CONTRA)
                case 3:
                    opcion3(resultados, historial)
                case 4:
                    opcion4(resultados, historial)
                case 5:
                    opcion5(historial)
                case 6:
                    print('SAliendo del programa....')
                    break
    except KeyboardInterrupt:
        print("Programa interrumpido...")
        sys.exit(0)
if __name__ == "__main__":
    main()
