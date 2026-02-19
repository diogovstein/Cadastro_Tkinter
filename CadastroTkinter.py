import tkinter as tk
from tkinter import messagebox, ttk
import csv
import os
# Verifica se o arquivo existe. Se não, cria com cabeçalho
arquivo="bdCadstro.csv"
if not os.path.exists(arquivo):
    with open(arquivo, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Nome", "Telefone", "Email"])      
def cadastrar():
    n= nome.get()
    t= tel.get()
    m= mail.get()
    nome.delete(0, tk.END)
    tel.delete(0, tk.END)
    mail.delete(0, tk.END)
    with open(arquivo, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([n, t, m])
        messagebox.showinfo("Cadastro", "Dados Cadastrados com sucesso!!!!!")
     
def listar():
    # Limpa a tabela antes de inserir novos dados
    for item in tabela.get_children():
        tabela.delete(item)

    with open(arquivo, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  # pula o cabeçalho
        for linha in reader:
            tabela.insert("", tk.END, values=linha)

cadastro=tk.Tk()
cadastro.title("Sistema Cadastro 1.0")
cadastro.geometry("350x600")
cadastro.resizable(False, False)

#frame topo
topo=tk.Frame(cadastro, bg="#DC143C")
topo.pack(fill="x")

tk.Label(topo, text="Cadastro de Pessoas", bg="#DC143C", fg="white", font=("verdana", 20)).pack()

#frame corpo
corpo=tk.Frame(cadastro, bg="#FFFAF0")
corpo.pack(expand=True, fill="both")
#labels corpo
tk.Label(corpo, text="Nome:", bg="#FFFAF0", fg="#DC143C", font=("arial black", 12)).grid(row=1, column=0, padx=5, pady=5)
tk.Label(corpo, text="Telefone:", bg="#FFFAF0", fg="#DC143C", font=("arial black", 12)).grid(row=2, column=0, padx=5, pady=5)
tk.Label(corpo, text="E-mail:", bg="#FFFAF0", fg="#DC143C", font=("arial black", 12)).grid(row=3, column=0, padx=5, pady=5)
#caixas de texto do corpo
nome=tk.Entry(corpo, fg="#191970", font=("Arial", 14))
nome.grid(row=1, column=1, padx=5, pady=5)
tel=tk.Entry(corpo, fg="#191970", font=("Arial", 14))
tel.grid(row=2, column=1, padx=5, pady=5)
mail=tk.Entry(corpo, fg="#191970", font=("Arial", 14))
mail.grid(row=3, column=1, padx=5, pady=5)

# frame para listagem
lista_frame = tk.Frame(cadastro, bg="#FFFAF0")
lista_frame.pack(fill="both", expand=True)

tabela = ttk.Treeview(lista_frame, columns=("Nome", "Telefone", "Email"), show="headings")
tabela.heading("Nome", text="Nome")
tabela.heading("Telefone", text="Telefone")
tabela.heading("Email", text="E-mail")

tabela.column("Nome", width=120)
tabela.column("Telefone", width=100)
tabela.column("Email", width=150)

tabela.pack(padx=10, pady=10, fill="both", expand=True)

#frame rodapé
fim=tk.Frame(cadastro, bg="#363636")
fim.pack(fill="x")

btnCadastrar=tk.Button(fim, text="Cadastrar", command=cadastrar, bg="#00FF00", fg="white", font=("Arial black", 12))
btnCadastrar.grid(row=1, column=1, pady=5, padx=5)

btnLer=tk.Button(fim, text="LER DADOS", command=listar, bg="#00BFFF", fg="white", font=("Arial black", 12))
btnLer.grid(row=1, column=2, pady=5, padx=5)


cadastro.mainloop()