import pytest

from app.biblioteca.emprestimo import calcular_multa_atraso

def test_devolucao_em_dia():
    assert calcular_multa_atraso(0) == 0.0

def test_dias_negativos():
    assert calcular_multa_atraso(-2) == -7.0

def test_atraso_leve_1_dia():
    assert calcular_multa_atraso(1) == 3.50

def test_atraso_leve_4_dias():
    assert calcular_multa_atraso(4) == 14.0

def test_atraso_leve_7_dias():
    assert calcular_multa_atraso(7) == 24.5

def test_atraso_prolongado_8_dias():
    assert calcular_multa_atraso(8) == 28.0

def test_atraso_prolongado_10_dias():
    assert calcular_multa_atraso(10) == 35.0

def test_desconto_professor():
    assert calcular_multa_atraso(dias_atraso=4, perfil_leitor="professor") == 7.0
    assert calcular_multa_atraso(dias_atraso=10, perfil_leitor="PROFESSOR ") == 17.5

def test_desconto_funcionario():
    assert calcular_multa_atraso(dias_atraso=10, perfil_leitor="funcionario") == 28.0

def test_teto_maximo_multa():
    assert calcular_multa_atraso(dias_atraso=25, perfil_leitor="aluno") == 60.0
