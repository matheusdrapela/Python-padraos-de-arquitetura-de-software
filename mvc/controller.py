import document as model

view = None

def atribuir_view(_view):
    global view
    view = _view

def adicionar_atendente(nome):
    resultado = model.adicionar_atendente(nome)
    if resultado == "nome vazio":
        view.alerta("Erro", "O nome do atendente não pode ser vazio.")
    elif resultado == "nome duplicado":
        view.alerta("Erro", "O nome do atendente já existe.")
    elif resultado == "sucesso":
        view.alerta("Sucesso", "Atendente adicionado com sucesso.")
        view.atualizar_interface()

def resetar_atendentes():
        model.resetar_atendentes()
        view.atualizar_interface()

def incrementar_vendas(indice):
    model.incrementar_vendas(indice)
    view.atualizar_interface()

def listar_atendentes():
    return model.obter_atendentes()