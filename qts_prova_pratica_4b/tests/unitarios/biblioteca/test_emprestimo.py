import pytest

from app.biblioteca.emprestimo import calcular_multa_atraso

def test_devolucao_em_dia():
    assert calcular_multa_atraso(0) == 0.0

def test_dias_negativos():git add .
    assert calcular_multa_atraso(-2) == 0.0

def test_atraso_leve_1_dia():
    assert calcular_multa_atraso(1) == 1.50

def test_atraso_leve_4_dias():
    assert calcular_multa_atraso(4) == 6.0

def test_atraso_leve_7_dias():
    assert calcular_multa_atraso(7) == 10.50

def test_atraso_prolongado_8_dias():
    assert calcular_multa_atraso(8) == 29.0

def test_atraso_prolongado_10_dias():
    assert calcular_multa_atraso(10) == 35.0



    