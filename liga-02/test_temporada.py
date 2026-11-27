import pytest 
from calculos.temporada import(
    contar,
    resultados_temporada,
    puntos_iterativa,
    puntos_recursiva,
    racha_victorias,
    con_victorias,
)

def test_contar():
    assert contar(["V", "D", "V"], "V") == 2

def test_resultados_temporada():
    assert resultados_temporada([3,1,2], [1,1,3]) == ["V", "E", "D"]
    with pytest.raises(ValueError):
        resultados_temporada([3,1], [1])

def test_puntos_iterativa_recursiva():
    resultados = ["V", "E", "D", "V"]
    assert puntos_iterativa(resultados) == puntos_recursiva(resultados)
    assert puntos_iterativa(resultados) == 7
def test_puntos_recursiva_recursion_error():
    lista_larga = ["V"] * 5000
    with pytest.raises(RecursionError):
        puntos_recursiva(lista_larga)

def test_racha_victorias():
    assert racha_victorias(["V", "V", "D", "V","V","V"]) == 3

def test_con_victorias():
    original = ["D"]
    nueva = con_victorias(original,2)
    assert nueva == ["D", "V","V"]
    assert original == ["D"]