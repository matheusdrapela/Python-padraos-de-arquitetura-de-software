import tkinter as tk
import tkinter.messagebox as messagebox
import controller

def alerta(titulo, mensagem):
    messagebox.showinfo(titulo, mensagem)

def atualizar_interface():
    for widget in quadro_atendentes.winfo_children():
        widget.destroy()

    for i, atendente in enumerate(controller.listar_atendentes()):
        texto = f"{atendente['nome']}: {atendente['vendas']} vendas"
        rotulo = tk.Label(quadro_atendentes, text=texto)
        rotulo.grid(row=i, column=0, sticky="w") 
    
        botao_incrementar = tk.Button(
        quadro_atendentes,
        text="+1",
        command=lambda indice=i: controller.incrementar_vendas(indice)
        )
        botao_incrementar.grid(row=i, column=1)

        #inteface primcipal
janela = tk.Tk()

janela.title("controle de vendas")

entrada_nome = tk.Entry(janela)

entrada_nome.pack(pady=5)

botao_adicionar = tk.Button(janela, text="Adicionar Atendente", command=lambda: [controller.adicionar_atendente(entrada_nome.get().strip()), entrada_nome.delete(0,tk.END)])
botao_adicionar.pack()

botao_resetar = tk.Button(janela, text="Resetar", command=controller.resetar_atendentes)
botao_resetar.pack()

quadro_atendentes = tk.Frame(janela)
quadro_atendentes.pack(pady=10)