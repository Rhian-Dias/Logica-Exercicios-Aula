
import tkinter as tk

l = 8
c = 8

cor_branca = "#FFFFFF"
cor_preta = "#000000"
cor_movimento = "#32CD32"
cor_cavalo = "#800080"

matriz = []

for i in range(l):
    linha = []
    for j in range(c):
        linha.append(".")
    matriz.append(linha)

movimentos = [
    (-2, -1),
    (-2, 1),
    (2, -1),
    (2, 1),
    (-1, -2),
    (-1, 2),
    (1, -2),
    (1, 2)
]

janela = tk.Tk()
janela.title("Movimento do Cavalo")
janela.geometry("800x600")
janela.minsize(650, 450)
janela.configure(bg="#172D43")

janela.grid_columnconfigure(0, weight=0, minsize=230)
janela.grid_columnconfigure(1, weight=1)
janela.grid_rowconfigure(0, weight=1)

frame_esquerdo = tk.Frame(
    janela,
    bg="#172D43",
    padx=15,
    pady=15
)
frame_esquerdo.grid(
    row=0,
    column=0,
    sticky="nsew"
)

frame_direito = tk.Frame(
    janela,
    bg="#172D43",
    padx=10,
    pady=15
)
frame_direito.grid(
    row=0,
    column=1,
    sticky="nsew"
)

titulo = tk.Label(
    frame_esquerdo,
    text="♞ MOVIMENTO\nDO CAVALO",
    font=("Arial", 19, "bold"),
    bg="#172D43",
    fg="white",
    justify="center"
)
titulo.pack(pady=(10, 15))

subtitulo = tk.Label(
    frame_esquerdo,
    text="Descubra os movimentos\npossiveis no tabuleiro.",
    font=("Arial", 10),
    bg="#172D43",
    fg="#BFD5E8",
    justify="center"
)
subtitulo.pack(pady=10)

tk.Label(
    frame_esquerdo,
    text="Linha (1 a 8):",
    font=("Arial", 11, "bold"),
    bg="#172D43",
    fg="white"
).pack(pady=(15, 5))

entrada_linha = tk.Entry(
    frame_esquerdo,
    font=("Arial", 14),
    width=10,
    justify="center"
)
entrada_linha.pack()

tk.Label(
    frame_esquerdo,
    text="Coluna (1 a 8):",
    font=("Arial", 11, "bold"),
    bg="#172D43",
    fg="white"
).pack(pady=(12, 5))

entrada_coluna = tk.Entry(
    frame_esquerdo,
    font=("Arial", 14),
    width=10,
    justify="center"
)
entrada_coluna.pack()

mensagem = tk.Label(
    frame_esquerdo,
    text="Informe a posicao\ninicial do cavalo",
    font=("Arial", 11, "bold"),
    bg="#172D43",
    fg="white",
    wraplength=200,
    justify="center"
)
mensagem.pack(pady=20)

botao_calcular = tk.Button(
    frame_esquerdo,
    text="CALCULAR MOVIMENTOS",
    font=("Arial", 10, "bold"),
    bg="#D4AF37",
    fg="#172D43",
    width=21,
    height=2,
    cursor="hand2",
    command=lambda: calcular()
)
botao_calcular.pack(pady=8)

botao_limpar = tk.Button(
    frame_esquerdo,
    text="LIMPAR TABULEIRO",
    font=("Arial", 10, "bold"),
    bg="#527B91",
    fg="white",
    width=21,
    height=2,
    cursor="hand2",
    command=lambda: limpar()
)
botao_limpar.pack(pady=8)

legenda = tk.Label(
    frame_esquerdo,
    text="LEGENDA\n\n♞ Cavalo\n\n* Movimento possivel\n\n. Casa vazia",
    font=("Arial", 10),
    bg="#172D43",
    fg="#BFD5E8",
    justify="left"
)
legenda.pack(pady=15)

titulo_tabuleiro = tk.Label(
    frame_direito,
    text="TABULEIRO DE XADREZ",
    font=("Arial", 16, "bold"),
    bg="#172D43",
    fg="white"
)
titulo_tabuleiro.pack(pady=(5, 10))

frame_tabuleiro = tk.Frame(
    frame_direito,
    bg="#172D43"
)
frame_tabuleiro.pack(expand=True)

botoes = []

for i in range(l):

    linha_botoes = []

    for j in range(c):

        cor = cor_branca if (i + j) % 2 == 0 else cor_preta

        botao = tk.Button(
            frame_tabuleiro,
            text=".",
            font=("Arial", 16, "bold"),
            bg=cor,
            fg="#808080",
            relief="flat",
            state="disabled",
            width=3,
            height=1
        )

        botao.grid(
            row=i,
            column=j,
            padx=1,
            pady=1,
            sticky="nsew"
        )

        linha_botoes.append(botao)

    botoes.append(linha_botoes)

for i in range(l):
    frame_tabuleiro.grid_rowconfigure(i, weight=1, uniform="tabuleiro")
    frame_tabuleiro.grid_columnconfigure(i, weight=1, uniform="tabuleiro")


def calcular():

    for i in range(l):
        for j in range(c):
            matriz[i][j] = "."

    try:
        linha_cavalo = int(entrada_linha.get())
        coluna_cavalo = int(entrada_coluna.get())

    except ValueError:
        mensagem.config(
            text="Digite numeros validos!",
            fg="#FF8585"
        )
        return

    if linha_cavalo < 1 or linha_cavalo > 8 or coluna_cavalo < 1 or coluna_cavalo > 8:

        mensagem.config(
            text="Posicao invalida!\nUtilize valores de 1 a 8.",
            fg="#FF8585"
        )
        return

    matriz[linha_cavalo - 1][coluna_cavalo - 1] = "C"

    quantidade = 0

    for movimento in movimentos:

        nova_linha = linha_cavalo + movimento[0]
        nova_coluna = coluna_cavalo + movimento[1]

        if nova_linha >= 1 and nova_linha <= 8 and nova_coluna >= 1 and nova_coluna <= 8:

            matriz[nova_linha - 1][nova_coluna - 1] = "*"
            quantidade = quantidade + 1

    for i in range(l):
        for j in range(c):

            if matriz[i][j] == "C":

                botoes[i][j].config(
                    text="♞",
                    font=("Arial", 22, "bold"),
                    bg=cor_cavalo,
                    fg="white"
                )

            elif matriz[i][j] == "*":

                botoes[i][j].config(
                    text="*",
                    bg=cor_movimento,
                    fg="black"
                )

            else:

                cor = cor_branca if (i + j) % 2 == 0 else cor_preta

                botoes[i][j].config(
                    text=".",
                    bg=cor,
                    fg="#808080"
                )

    mensagem.config(
        text=str(quantidade) + "\nmovimentos possiveis!",
        fg="#8FE2B0"
    )


def limpar():

    for i in range(l):
        for j in range(c):

            matriz[i][j] = "."

            cor = cor_branca if (i + j) % 2 == 0 else cor_preta

            botoes[i][j].config(
                text=".",
                font=("Arial", 16, "bold"),
                bg=cor,
                fg="#808080"
            )

    entrada_linha.delete(0, tk.END)
    entrada_coluna.delete(0, tk.END)

    mensagem.config(
        text="Informe a posicao\ninicial do cavalo",
        fg="white"
    )


def redimensionar(event):

    largura = frame_direito.winfo_width() - 30
    altura = frame_direito.winfo_height() - 100

    tamanho = min(largura, altura) // 8

    if tamanho < 1:
        return

    largura_fonte = max(8, min(22, tamanho // 2))

    for i in range(l):
        for j in range(c):

            botoes[i][j].config(
                width=max(1, tamanho // 9),
                height=max(1, tamanho // 22),
                font=("Arial", largura_fonte, "bold")
            )


frame_direito.bind("<Configure>", redimensionar)

janela.mainloop()
