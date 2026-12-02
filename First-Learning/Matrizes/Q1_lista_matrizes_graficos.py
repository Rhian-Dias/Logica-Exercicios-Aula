import tkinter as tk
import random


l = 5
c = 5

matriz = []

for i in range(1, l+1):
    linha = []
    for j in range(1, c+1):
        linha.append(0)
    matriz.append(linha)


l_tesouro = random.randint(1, l)
c_tesouro = random.randint(1, c)

tentativas = 0
tesouro_encontrado = False


janela = tk.Tk()
janela.title("Caca ao Tesouro")
janela.geometry("520x760")
janela.configure(bg="#172D43")
janela.resizable(True, True)
janela.minsize(480, 680)


titulo = tk.Label(
    janela,
    text="CAÇA AO TESOURO",
    font=("Arial", 22, "bold"),
    bg="#172D43",
    fg="white"
)
titulo.pack(pady=10)

subtitulo = tk.Label(
    janela,
    text="Encontre o tesouro escondido!",
    font=("Arial", 11),
    bg="#172D43",
    fg="#BFD5E8"
)
subtitulo.pack()

contador = tk.Label(
    janela,
    text="Tentativas: 0",
    font=("Arial", 14, "bold"),
    bg="#29435A",
    fg="white",
    width=25,
    pady=10
)
contador.pack(pady=10)

mensagem = tk.Label(
    janela,
    text="Escolha uma posição no mapa!",
    font=("Arial", 12, "bold"),
    bg="#172D43",
    fg="white"
)
mensagem.pack(pady=5)


frame_matriz = tk.Frame(janela, bg="#172D43")
frame_matriz.pack(pady=5)


def procurar(i, j):

    global tentativas, tesouro_encontrado

    if tesouro_encontrado:
        return

    tentativas += 1
    contador.config(text="Tentativas: " + str(tentativas))


    if i == l_tesouro and j == c_tesouro:

        tesouro_encontrado = True

        botoes[i-1][j-1].config(
            text="💎",
            bg="#D4AF37",
            state="disabled"
        )

        mensagem.config(
    text="🏆 TESOURO ENCONTRADO! 🏆",
    fg="#FFD166",
    font=("Arial", 14, "bold")
)

    else:

        
        distancia = abs(i - l_tesouro) + abs(j - c_tesouro)

        if distancia == 1:
            dica = "Muito perto!"
            cor = "#8FE2B0"

        elif distancia <= 3:
            dica = "Perto!"
            cor = "#FFD166"

        else:
            dica = "Longe!"
            cor = "#FF8585"

        mensagem.config(text=dica, fg=cor)

    
        botoes[i-1][j-1].config(
            text="🔎",
            bg="#527B91",
            state="disabled"
        )


botoes = []

for i in range(1, l+1):

    linha_botoes = []

    for j in range(1, c+1):

        botao = tk.Button(
            frame_matriz,
            text="⬜",
            font=("Arial", 20),
            width=5,
            height=2,
            bg="#315575",
            fg="white",
            activebackground="#527B91",
            command=lambda x=i, y=j: procurar(x, y)
        )

        botao.grid(row=i, column=j, padx=4, pady=4)

        linha_botoes.append(botao)

    botoes.append(linha_botoes)


def reiniciar():

    global tentativas, tesouro_encontrado
    global l_tesouro, c_tesouro

    tentativas = 0
    tesouro_encontrado = False

    l_tesouro = random.randint(1, l)
    c_tesouro = random.randint(1, c)

    contador.config(text="Tentativas: 0")
    mensagem.config(
        text="Escolha uma posicao no mapa!",
        fg="white"
    )

    for i in range(l):
        for j in range(c):

            botoes[i][j].config(
                text="⬜",
                bg="#315575",
                state="normal"
            )


botao_reiniciar = tk.Button(
    janela,
    text="🔄 NOVO JOGO",
    font=("Arial", 15, "bold"),
    bg="#D4AF37",
    fg="#172D43",
    activebackground="#F1C75B",
    activeforeground="#172D43",
    width=22,
    height=2,
    relief="raised",
    bd=4,
    cursor="hand2",
    command=reiniciar
)

botao_reiniciar.pack(pady=15)


janela.mainloop()
