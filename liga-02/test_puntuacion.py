"""Pruebas unitarias para el módulo calculos.puntuacion."""

import pytest

from calculos.puntuacion import (
    DERROTA,
    EMPATE,
    VICTORIA,
    porcentaje,
    puntos_partida,
    resultado_partida,
    victorias_necesarias,
)


def test_resultado_partida_validos() -> None:
    assert resultado_partida(3, 1) == VICTORIA
    assert resultado_partida(2, 2) == EMPATE
    assert resultado_partida(0, 2) == DERROTA


def test_resultado_partida_goles_negativos() -> None:
    with pytest.raises(ValueError):
        resultado_partida(-1, 0)
    with pytest.raises(ValueError):
        resultado_partida(1, -2)


def test_puntos_partida_validos() -> None:
    assert puntos_partida(VICTORIA) == 3
    assert puntos_partida(EMPATE) == 1
    assert puntos_partida(DERROTA) == 0


def test_puntos_partida_no_valido() -> None:
    with pytest.raises(ValueError):
        puntos_partida("X")


def test_porcentaje_valido() -> None:
    assert porcentaje(1, 3) == 33.3
    assert porcentaje(6, 12) == 50.0
    assert porcentaje(0, 12) == 0.0


def test_porcentaje_total_no_valido() -> None:
    with pytest.raises(ValueError):
        porcentaje(5, 0)
    with pytest.raises(ValueError):
        porcentaje(5, -3)


def test_victorias_necesarias() -> None:
    assert victorias_necesarias(21, 31) == 4
    assert victorias_necesarias(30, 30) == 0
    assert victorias_necesarias(35, 30) == 0
