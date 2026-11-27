from typing import Final
from calculos.puntuacion import porcentaje, puntos_partida
from calculos.temporada import contar, resultados_temporada, racha_victorias
from entrada import pedir_entero
import sys

CODIGO_EQUIPO: Final[str] = "LIGA-02"
NOMBRE_EQUIPO: Final[str] = "Halcones del LEvante"
GOLES_FAVOR: Final[list[int]] = [1,1,2,5,4,0,4,5,2,3,3,4]
GOLES_CONTRA: Final[list[int]] = [0,3,2,2,2,3,4,1,1,3,3,0]
OBJETIVO_PUNTOS: Final[int]= 32

VERSION = Final[str] = '1.0.0'
AUTORES: list[str] = ['Iker', 'David']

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

    registrar(historial)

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
            opcion = pedir_entero("Opcion: ", 1,6)

            match opcion:
                case 1:
                    opcion1(resultados,historial)
                case 2:
                    opcion2(resultados, historial, GOLES_FAVOR, GOLES_CONTRA)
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
