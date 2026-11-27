FATOR_PAGAMENTO_PERFIL = {
    "aluno": 1.0,
    "funcionario": 0.80,
    "professor": 0.50
}
TETO_MAXIMO_MULTA = 60.0
def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:

    multa_base = dias_atraso * 3.5
    perfil = perfil_leitor.strip().lower()
    fator = FATOR_PAGAMENTO_PERFIL.get(perfil, 1.0)
    multa_com_desconto = multa_base * fator

    return min(multa_com_desconto, TETO_MAXIMO_MULTA)