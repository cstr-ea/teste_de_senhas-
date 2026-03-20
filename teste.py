import re

def analisar_senha(senha):
    # Critérios
    tem_maiuscula = re.search(r"[A-Z]", senha)
    tem_minuscula = re.search(r"[a-z]", senha)
    tem_numero = re.search(r"[0-9]", senha)
    tem_especial = re.search(r"[!@#$%^&*(),.?\":{}|<>]", senha)
    tamanho_ok = len(senha) >= 8

    # Contador de critérios atendidos
    pontos = sum([
        bool(tem_maiuscula),
        bool(tem_minuscula),
        bool(tem_numero),
        bool(tem_especial),
        tamanho_ok
    ])

    # Classificação
    if pontos == 5:
        return "Senha FORTE "
    elif pontos >= 3:
        return "Senha MÉDIA "
    else:
        return "Senha FRACA "


# Teste
senha = input("Digite sua senha: ")
resultado = analisar_senha(senha)
print(resultado)
