
import tkinter as tk

l = 8
c = 8

cor_branca = "#FFFFFF"
cor_preta = "#000000"
cor_movimento = "#32CD32"
cor_peca = "#800080"

matriz = []

for i in range(l):
    linha = []
    for j in range(c):
        linha.append(".")
    matriz.append(linha)

pecas = {
    "Rei": "♔",
    "Rainha": "♕",
    "Torre": "♖",
    "Bispo": "♗",
    "Cavalo": "♘",
    "Peao": "♙"
}

janela = tk.Tk()
janela.title("Movimentos das Pecas de Xadrez")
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
frame_esquerdo.grid(row=0, column=0, sticky="nsew")

frame_direito = tk.Frame(
    janela,
    bg="#172D43",
    padx=10,
    pady=15
)
frame_direito.grid(row=0, column=1, sticky="nsew")

titulo = tk.Label(
    frame_esquerdo,
    text="♟ XADREZ",
    font=("Arial", 22, "bold"),
    bg="#172D43",
    fg="white"
)
titulo.pack(pady=(5, 10))

subtitulo = tk.Label(
    frame_esquerdo,
    text="Movimentos das pecas",
    font=("Arial", 11),
    bg="#172D43",
    fg="#BFD5E8"
)
subtitulo.pack(pady=5)

tk.Label(
    frame_esquerdo,
    text="Escolha a peca:",
    font=("Arial", 11, "bold"),
    bg="#172D43",
    fg="white"
).pack(pady=(15, 5))

peca_selecionada = tk.StringVar(value="Cavalo")

seletor_peca = tk.OptionMenu(
    frame_esquerdo,
    peca_selecionada,
    *pecas.keys()
)
seletor_peca.config(
    font=("Arial", 12),
    bg="#527B91",
    fg="white",
    width=16,
    activebackground="#66849A",
    activeforeground="white"
)
seletor_peca.pack()

tk.Label(
    frame_esquerdo,
    text="Cor do Peao:",
    font=("Arial", 11, "bold"),
    bg="#172D43",
    fg="white"
).pack(pady=(12, 5))

cor_selecionada = tk.StringVar(value="Branca")

seletor_cor = tk.OptionMenu(
    frame_esquerdo,
    cor_selecionada,
    "Branca",
    "Preta"
)
seletor_cor.config(
    font=("Arial", 12),
    bg="#527B91",
    fg="white",
    width=16
)
seletor_cor.pack()

tk.Label(
    frame_esquerdo,
    text="Linha (1 a 8):",
    font=("Arial", 11, "bold"),
    bg="#172D43",
    fg="white"
).pack(pady=(12, 5))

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
).pack(pady=(10, 5))

entrada_coluna = tk.Entry(
    frame_esquerdo,
    font=("Arial", 14),
    width=10,
    justify="center"
)
entrada_coluna.pack()

mensagem = tk.Label(
    frame_esquerdo,
    text="Escolha uma peca e\ninforme sua posicao",
    font=("Arial", 11, "bold"),
    bg="#172D43",
    fg="white",
    wraplength=200,
    justify="center"
)
mensagem.pack(pady=15)

frame_botoes = tk.Frame(
    frame_esquerdo,
    bg="#172D43"
)
frame_botoes.pack(pady=5)

botao_calcular = tk.Button(
    frame_botoes,
    text="CALCULAR",
    font=("Arial", 10, "bold"),
    bg="#D4AF37",
    fg="#172D43",
    width=19,
    height=2,
    cursor="hand2",
    command=lambda: calcular()
)
botao_calcular.pack(pady=5)

botao_limpar = tk.Button(
    frame_botoes,
    text="LIMPAR TABULEIRO",
    font=("Arial", 10, "bold"),
    bg="#527B91",
    fg="white",
    width=19,
    height=2,
    cursor="hand2",
    command=lambda: limpar()
)
botao_limpar.pack(pady=5)

legenda = tk.Label(
    frame_esquerdo,
    text="LEGENDA\n\n♟ Peca selecionada\n\n* Movimento possivel\n\n. Casa vazia",
    font=("Arial", 10),
    bg="#172D43",
    fg="#BFD5E8",
    justify="left"
)
legenda.pack(pady=10)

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
    frame_tabuleiro.grid_rowconfigure(
        i,
        weight=1,
        uniform="tabuleiro"
    )
    frame_tabuleiro.grid_columnconfigure(
        i,
        weight=1,
        uniform="tabuleiro"
    )


def calcular():

    for i in range(l):
        for j in range(c):
            matriz[i][j] = "."

    try:
        linha_peca = int(entrada_linha.get())
        coluna_peca = int(entrada_coluna.get())

    except ValueError:
        mensagem.config(
            text="Digite numeros validos!",
            fg="#FF8585"
        )
        return

    if linha_peca < 1 or linha_peca > 8 or coluna_peca < 1 or coluna_peca > 8:

        mensagem.config(
            text="Posicao invalida!\nUtilize valores de 1 a 8.",
            fg="#FF8585"
        )
        return

    peca = peca_selecionada.get()

    matriz[linha_peca - 1][coluna_peca - 1] = "C"

    movimentos_possiveis = []

    if peca == "Cavalo":

        movimentos_possiveis = [
            (-2, -1), (-2, 1),
            (2, -1), (2, 1),
            (-1, -2), (-1, 2),
            (1, -2), (1, 2)
        ]

    elif peca == "Rei":

        movimentos_possiveis = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]

    elif peca == "Torre":

        movimentos_possiveis = [
            (-1, 0), (1, 0),
            (0, -1), (0, 1)
        ]

    elif peca == "Bispo":

        movimentos_possiveis = [
            (-1, -1), (-1, 1),
            (1, -1), (1, 1)
        ]

    elif peca == "Rainha":

        movimentos_possiveis = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),            (0, 1),
            (1, -1),  (1, 0),   (1, 1)
        ]

    quantidade = 0

    if peca == "Cavalo" or peca == "Rei":

        for movimento in movimentos_possiveis:

            nova_linha = linha_peca + movimento[0]
            nova_coluna = coluna_peca + movimento[1]

            if 1 <= nova_linha <= 8 and 1 <= nova_coluna <= 8:

                matriz[nova_linha - 1][nova_coluna - 1] = "*"
                quantidade += 1

    elif peca == "Peao":

        if cor_selecionada.get() == "Branca":
            direcao = -1
            linha_inicial = 7
        else:
            direcao = 1
            linha_inicial = 2

        nova_linha = linha_peca + direcao

        if 1 <= nova_linha <= 8:

            matriz[nova_linha - 1][coluna_peca - 1] = "*"
            quantidade += 1

            if linha_peca == linha_inicial:

                segunda_linha = linha_peca + (2 * direcao)

                if 1 <= segunda_linha <= 8:

                    matriz[segunda_linha - 1][coluna_peca - 1] = "*"
                    quantidade += 1

    else:

        for movimento in movimentos_possiveis:

            direcao_linha = movimento[0]
            direcao_coluna = movimento[1]

            nova_linha = linha_peca + direcao_linha
            nova_coluna = coluna_peca + direcao_coluna

            while 1 <= nova_linha <= 8 and 1 <= nova_coluna <= 8:

                matriz[nova_linha - 1][nova_coluna - 1] = "*"
                quantidade += 1

                nova_linha += direcao_linha
                nova_coluna += direcao_coluna

    for i in range(l):
        for j in range(c):

            if matriz[i][j] == "C":

                botoes[i][j].config(
                    text=pecas[peca],
                    font=("Arial", 22, "bold"),
                    bg=cor_peca,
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
                    font=("Arial", 16, "bold"),
                    bg=cor,
                    fg="#808080"
                )

    mensagem.config(
        text=peca + ":\n" + str(quantidade) + " movimentos possiveis!",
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
        text="Escolha uma peca e\ninforme sua posicao",
        fg="white"
    )


def redimensionar(event):

    largura = frame_direito.winfo_width() - 30
    altura = frame_direito.winfo_height() - 100

    tamanho = min(largura, altura) // 8

    if tamanho < 1:
        return

    fonte = max(8, min(22, tamanho // 2))

    for i in range(l):
        for j in range(c):

            botoes[i][j].config(
                font=("Arial", fonte, "bold")
            )


frame_direito.bind("<Configure>", redimensionar)

janela.mainloop()
