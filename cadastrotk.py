import tkinter as tk
from tkinter import messagebox, font, ttk
from datetime import datetime

janela = tk.Tk()

janela.tk.call('source', 'forest-dark.tcl')
style = ttk.Style(janela)
style.theme_use('forest-dark')
janela.configure(bg="#313131")

janela.title("Cadastro do cliente")
janela.geometry("1000x600")
janela.minsize(1000, 600)


container = ttk.Frame(janela)
container.pack(expand=True, padx=20, pady=20)
container.columnconfigure(0, weight=1)
container.columnconfigure(1, weight=2)

fonte_titulo = font.Font(family="Verdana", size=18, weight="bold")
fonte_rotulo = font.Font(family="Verdana", size=12)
fonte_entrada = font.Font(family="Verdana", size=12)
fonte_botao = font.Font(family="Verdana", size=12, weight="bold")

style.configure("TLabel", font=fonte_rotulo)
style.configure("TEntry", font=fonte_entrada)
style.configure("Accent.TButton", font=fonte_botao)

def ajustar_fonte(event):
    if event.widget == janela:
        escala = max(0.9, min(1.3, event.width / 550))
        fonte_titulo.configure(size=round(18 * escala))
        fonte_rotulo.configure(size=round(12 * escala))
        fonte_entrada.configure(size=round(12 * escala))
        fonte_botao.configure(size=round(12 * escala))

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


class PlaceholderEntry(tk.Entry):
    def __init__(self, master=None, placeholder="PLACEHOLDER", color='grey', **kwargs):
        super().__init__(master, **kwargs)
        
        self.placeholder = placeholder
        self.placeholder_color = color
        self.default_fg_color = (
        self.cget("fg") if self.cget("fg") else "#ffffff")

        self.bind("<FocusIn>", self.focus_in)
        self.bind("<FocusOut>", self.focus_out)

        self.configure(font=fonte_entrada)
        self.configure(width=40)
        self.configure(highlightthickness=2)
        self.configure(relief="solid")
        self.configure(borderwidth=0)
        self.configure(highlightbackground="#217346")

        self.grid(ipady=5)
        
        self.put_placeholder()

    def put_placeholder(self):
        if not self.get():
            self.insert(0, self.placeholder)
            self['fg'] = self.placeholder_color

    def focus_in(self, *args):
        if self.get() == self.placeholder and self.cget("fg") == str(
            self.placeholder_color
        ):
            self.delete("0", "end")
            self.config(fg=self.default_fg_color)

    def focus_out(self, *args):
        if not self.get():
            self.put_placeholder()

def cadastro():
    nome = entrada_nome.get().strip()
    sobrenome = entrada_sobrenome.get().strip()
    cpf = entrada_cpf.get().replace(".", "").replace("-", "")
    data_nasc = entrada_data_nasc.get().strip()
    sexo = entrada_sexo.get().strip().upper()
    email = entrada_email.get().strip()
    telefone = entrada_telefone.get().strip().replace("(", "").replace(")", "").replace("-", "").replace(" ", "")

    if nome == "" and sobrenome == "" and cpf == "" and data_nasc == "" and sexo == "" and email == "" and telefone == "":
        messagebox.showerror("Erro", "Digite alguma coisa!")
        return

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

ttk.Label(
container,
text="Nome:",
font=fonte_rotulo
).grid(
row=1,
column=0,
padx=10,
pady=5,
sticky="e"
)

entrada_nome = PlaceholderEntry(
    container,
    placeholder=" Ex: Camilla",
)
entrada_nome.grid(
row=1,
column=1,
padx=10,
pady=5,
)

ttk.Label(
container,
text="Sobrenome:",
font=fonte_rotulo
).grid(
row=2,
column=0,
padx=10,
pady=5,
sticky="e"
)

entrada_sobrenome = PlaceholderEntry(
    container,
    placeholder=" Ex: Silva",
)
entrada_sobrenome.grid(
row=2,
column=1,
padx=10,
pady=5,
)

ttk.Label(
container,
text="CPF:",
font=fonte_rotulo
).grid(
row=3,
column=0,
padx=10,
pady=5,
sticky="e"
)
entrada_cpf = PlaceholderEntry(
    container,
    placeholder=" (XXX.XXX.XXX-XX)",
)

entrada_cpf.grid(
row=3,
column=1,
padx=10,
pady=5,
)

ttk.Label(
container,
text="Data de Nascimento:",
font=fonte_rotulo
).grid(
row=4,
column=0,
padx=10,
pady=5,
sticky="e"
)
entrada_data_nasc = PlaceholderEntry(
    container,
    placeholder=" dd/mm/yyyy",
)

entrada_data_nasc.grid(
row=4,
column=1,
padx=10,
pady=5,
)

ttk.Label(
container,
text="Sexo:",
font=fonte_rotulo
).grid(
row=5,
column=0,
padx=10,
pady=5,

sticky="e"
)
entrada_sexo = PlaceholderEntry(
    container,
    placeholder=" M ou F",
)

entrada_sexo.grid(
row=5,
column=1,
padx=10,
pady=5,
)

ttk.Label(
container,
text="Email:",
font=fonte_rotulo
).grid(
row=6,
column=0,
padx=10,
pady=5,
sticky="e"
)

entrada_email = PlaceholderEntry(
    container,
    placeholder=" seunome@dominio.com",
)
entrada_email.grid(
row=6,
column=1,
padx=10,
pady=5,
)


ttk.Label(
    container,
    text="Telefone:",
    font=fonte_rotulo
).grid(
row=7,
column=0,
padx=5,
pady=5,
sticky="e"
)

entrada_telefone = PlaceholderEntry(
    container,
    placeholder=" (XX) XXXX-XXXX",
)

entrada_telefone.grid(
row=7,
column=1,
padx=10,
pady=5,
)


ttk.Button(
    container,
    text="Cadastrar",
    command= lambda: cadastro(),
    width=18,
    style="Accent.TButton"
).grid(row=8, column=0, columnspan=2, pady=20)

janela.bind("<Configure>", ajustar_fonte)

janela.mainloop()
