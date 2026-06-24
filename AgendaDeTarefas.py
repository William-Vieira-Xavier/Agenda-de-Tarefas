import tkinter as tk
from tkinter import messagebox, ttk


def adicionar_tarefa():
    nova_tarefa = entrada_tarefa.get().strip()
    if nova_tarefa:
        tarefas.append(nova_tarefa)
        atualizar_listas()
        entrada_tarefa.delete(0, tk.END)
    else:
        messagebox.showwarning("Aviso", "Digite alguma tarefa antes de adicionar!")

def concluir_tarefa():
    try:
        selecionado = lista_a_fazer.curselection()[0]
        tarefa_feita = tarefas.pop(selecionado)
        tarefas_concluidas.append(tarefa_feita)
        atualizar_listas()
    except IndexError:
        messagebox.showwarning("Aviso", "Selecione uma tarefa da lista 'A Fazer' para concluir.")

def excluir_tarefa():
    try:
        if lista_a_fazer.curselection():
            selecionado = lista_a_fazer.curselection()[0]
            tarefas.pop(selecionado)
        elif lista_concluidas.curselection():
            selecionado = lista_concluidas.curselection()[0]
            tarefas_concluidas.pop(selecionado)
        else:
            raise IndexError
        
        atualizar_listas()
    except IndexError:
        messagebox.showwarning("Aviso", "Selecione uma tarefa em qualquer uma das listas para excluir.")

def atualizar_listas():
    lista_a_fazer.delete(0, tk.END)
    lista_concluidas.delete(0, tk.END)
    
    for tarefa in tarefas:
        lista_a_fazer.insert(tk.END, f" ☐ {tarefa}")
        
    for tarefa in tarefas_concluidas:
        lista_concluidas.insert(tk.END, f" ✔ {tarefa}")
        
    lbl_a_fazer.config(text=f"A Fazer ({len(tarefas)}):")
    lbl_concluidas.config(text=f"Concluídas ({len(tarefas_concluidas)}):")


# Listas de armazenamento (substituindo o backend antigo)
tarefas = []
tarefas_concluidas = []

# Janela Principal
janela = tk.Tk()
janela.title("AGENDA DE TAREFAS")
janela.geometry("500x550")
janela.configure(bg="#f0f0f0")

# Título Principal
titulo = tk.Label(janela, text="AGENDA DE TAREFAS", font=("Arial", 16, "bold"), bg="#f0f0f0", fg="#333333")
titulo.pack(pady=15)

# --- Área de Entrada (Nova Tarefa) ---
frame_entrada = tk.Frame(janela, bg="#f0f0f0")
frame_entrada.pack(pady=10)

entrada_tarefa = ttk.Entry(frame_entrada, width=35, font=("Arial", 11))
entrada_tarefa.grid(row=0, column=0, padx=5, ipady=3)
# Permite adicionar a tarefa também apertando a tecla "Enter"
entrada_tarefa.bind("<Return>", lambda event: adicionar_tarefa())

btn_adicionar = ttk.Button(frame_entrada, text="Adicionar", command=adicionar_tarefa)
btn_adicionar.grid(row=0, column=1, padx=5)

# --- Área das Listas (Lado a Lado) ---
frame_listas = tk.Frame(janela, bg="#f0f0f0")
frame_listas.pack(pady=10, fill=tk.BOTH, expand=True, padx=20)

# Coluna: A Fazer
frame_a_fazer = tk.Frame(frame_listas, bg="#f0f0f0")
frame_a_fazer.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

lbl_a_fazer = tk.Label(frame_a_fazer, text="A Fazer (0):", font=("Arial", 10, "bold"), bg="#f0f0f0")
lbl_a_fazer.pack(anchor="w")

lista_a_fazer = tk.Listbox(frame_a_fazer, font=("Arial", 10), selectbackground="#a6a6a6")
lista_a_fazer.pack(fill=tk.BOTH, expand=True)

# Coluna: Concluídas
frame_concluidas = tk.Frame(frame_listas, bg="#f0f0f0")
frame_concluidas.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)

lbl_concluidas = tk.Label(frame_concluidas, text="Concluídas (0):", font=("Arial", 10, "bold"), bg="#f0f0f0")
lbl_concluidas.pack(anchor="w")

lista_concluidas = tk.Listbox(frame_concluidas, font=("Arial", 10), fg="green", selectbackground="#a6a6a6")
lista_concluidas.pack(fill=tk.BOTH, expand=True)

# --- Área de Botões de Ação ---
frame_botoes = tk.Frame(janela, bg="#f0f0f0")
frame_botoes.pack(pady=20)

btn_concluir = ttk.Button(frame_botoes, text="Concluir Selecionada", command=concluir_tarefa)
btn_concluir.grid(row=0, column=0, padx=10, ipady=5)

btn_excluir = ttk.Button(frame_botoes, text="Excluir Selecionada", command=excluir_tarefa)
btn_excluir.grid(row=0, column=1, padx=10, ipady=5)

# Inicia o loop da interface gráfica
janela.mainloop()