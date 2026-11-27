LIMITE_ATRASO_LEVE = 7
VALOR_DIARIA_LEVE = 1.50
VALOR_DIARIA_GRAVE = 3.00
TAXA_FIXA_GRAVE = 5.00

def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
    multa_base = dias_atraso * 3.5
    perfil = perfil_leitor.strip().lower()

    if perfil == "professor":
        multa = multa_base * 0.5
    elif perfil == "funcionario":
        multa = multa_base * 0.8 
    else:
        multa = multa_base

    if multa > 60.0:
        multa = 60.0

    return multa
