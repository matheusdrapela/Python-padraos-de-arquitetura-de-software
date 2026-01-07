atendentes = []

def adicionar_atendente(nome):

    if not nome:
        return "nome vazio"
    
    if nome in [a["nome"] for a in atendentes]:
        return "nome duplicado"
    
    atendentes.append({"nome": nome, "vendas": 0})
    return "sucesso"

def resetar_atendentes():
    atendentes.clear()


def incrementar_vendas(indice):
    atendentes[indice]["vendas"] += 1

def obter_atendentes():
    return atendentes
