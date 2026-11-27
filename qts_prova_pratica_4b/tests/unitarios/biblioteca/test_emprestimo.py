import pytest

from app.biblioteca.emprestimo import calcular_multa_atraso

def test_devolucao_em_dia():
    assert calcular_multa_atraso(0) == 0.0

def test_dias_negativos():
    assert calcular_multa_atraso(-2) == 0.0





    