import tkinter as tk
from tkinter import messagebox, font, ttk
from datetime import datetime

janela = tk.Tk()

janela.tk.call('source', 'forest-dark.tcl')
style = ttk.Style(janela)
style.theme_use('forest-dark')

janela.configure(bg="#313131")

janela.title("Cadastro do cliente")
janela.geometry("550x450")
janela.minsize(550, 450)

container = ttk.Frame(janela)
container.pack(expand=True, padx=20, pady=20)
container.columnconfigure(0, weight=1)
container.columnconfigure(1, weight=2)

fonte_titulo = font.Font(family="Arial", size=16, weight="bold")
fonte_rotulo = font.Font(family="Arial", size=11)
fonte_entrada = font.Font(family="Arial", size=11)
fonte_botao = font.Font(family="Arial", size=11, weight="bold")

style.configure("TLabel", font=fonte_rotulo)
style.configure("TEntry", font=fonte_entrada)
style.configure("Accent.TButton", font=fonte_botao)

def ajustar_fonte(event):
    if event.widget == janela:
        escala = max(0.9, min(1.2, event.width / 550))
        fonte_titulo.configure(size=round(16 * escala))
        fonte_rotulo.configure(size=round(11 * escala))
        fonte_entrada.configure(size=round(11 * escala))
        fonte_botao.configure(size=round(11 * escala))

clientes = []

class Cliente:
    def __init__(self, nome, sobrenome, cpf, data_nasc, sexo, email, telefone):
        self.nome = nome
        self.sobrenome = sobrenome
        self.cpf = cpf
        self.data_nasc = data_nasc
        self.sexo = sexo
        self.email = email
        self.telefone = telefone

def cadastro():
    nome = entrada_nome.get().strip()
    sobrenome = entrada_sobrenome.get().strip()
    cpf = entrada_cpf.get().replace(".", "").replace("-", "")
    data_nasc = entrada_data_nasc.get().strip()
    sexo = entrada_sexo.get().strip().upper()
    email = entrada_email.get().strip()
    telefone = entrada_telefone.get().strip().replace("(", "").replace(")", "").replace("-", "").replace(" ", "")

    if nome == "":
        messagebox.showerror("Erro", "Nome inválido. Digite apenas letras.")
        return
    
    if sobrenome == "":
        messagebox.showerror("Erro", "Sobrenome inválido. Digite apenas letras.")
        return

    if cpf == "" or len(cpf) != 11 or not cpf.isdigit():
        messagebox.showerror("Erro", "CPF é obrigatório e deve ter 11 dígitos.")
        return

    try:
        if len(data_nasc) != 10:
            raise ValueError
        datetime.strptime(data_nasc, "%d/%m/%Y")
    except ValueError:
        messagebox.showerror("Erro", "Data de nascimento inválida. Digite no formato dd/mm/yyyy.")
        return

    if sexo not in ["M", "F"]:
        messagebox.showerror("Erro", "Sexo é obrigatório. Apenas 'M' ou 'F' são aceitos.")
        return

    if email == "" or "@" not in email or "." not in email:
        messagebox.showerror("Erro", "Email é obrigatório. Apenas emails válidos são aceitos.")
        return

    if not telefone.isdigit() or len(telefone) < 10:
        messagebox.showerror("Erro", "Telefone inválido. Digite apenas números com DDD (mínimo 10 dígitos).")
        return
        
    if telefone.startswith("55") and len(telefone) > 11:
        messagebox.showerror("Erro", "Não inclua o código do país (55) no início do número.")
        return

    for entrada in [entrada_nome, entrada_sobrenome, entrada_cpf, entrada_data_nasc, entrada_sexo, entrada_email, entrada_telefone]:
        entrada.delete(0, tk.END)
        
    novo_cliente = Cliente(nome, sobrenome, cpf, data_nasc, sexo, email, telefone)
    clientes.append(novo_cliente)
    messagebox.showinfo("Sucesso", f"Cliente cadastrado: {novo_cliente.nome} {novo_cliente.sobrenome}")

titulo = ttk.Label(container, text="Cadastro de clientes", font=fonte_titulo)
titulo.grid(row=0, column=0, columnspan=2, pady=(10, 20), sticky="n")

campos = [
    ("Nome:", "entrada_nome"),
    ("Sobrenome:", "entrada_sobrenome"),
    ("CPF (XXX.XXX.XXX-XX):", "entrada_cpf"),
    ("Data de Nascimento (dd/mm/yyyy):", "entrada_data_nasc"),
    ("Sexo (M/F):", "entrada_sexo"),
    ("Email (seunome@dominio.com):", "entrada_email"),
    ("Telefone (XX) XXXX-XXXX:", "entrada_telefone")
]

entradas = {}
for i, (texto, var_nome) in enumerate(campos, start=1):
    ttk.Label(container, text=texto).grid(row=i, column=0, padx=10, pady=6, sticky="e")
    entry = ttk.Entry(container, width=30)
    entry.grid(row=i, column=1, padx=10, pady=6, sticky="w")
    entradas[var_nome] = entry

entrada_nome = entradas["entrada_nome"]
entrada_sobrenome = entradas["entrada_sobrenome"]
entrada_cpf = entradas["entrada_cpf"]
entrada_data_nasc = entradas["entrada_data_nasc"]
entrada_sexo = entradas["entrada_sexo"]
entrada_email = entradas["entrada_email"]
entrada_telefone = entradas["entrada_telefone"]

ttk.Button(
    container,
    text="Cadastrar",
    command=cadastro,
    width=18,
    style="Accent.TButton"
).grid(row=8, column=0, columnspan=2, pady=20)

janela.bind("<Configure>", ajustar_fonte)

janela.mainloop()
