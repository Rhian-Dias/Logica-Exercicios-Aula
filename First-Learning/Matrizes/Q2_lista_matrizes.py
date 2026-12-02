l = 8
c = 8

matriz = []

for i in range(l):
    linha = []
    for j in range(c):
        linha.append(".")
    matriz.append(linha)


l_cavalo = int(input("Digite a linha do cavalo entre 1 e 8: "))
c_cavalo = int(input("Digite a coluna do cavalo entre 1 e 8: "))


if l_cavalo < 1 or l_cavalo > 8 or c_cavalo < 1 or c_cavalo > 8:

    print("Posicao invalida! O tabuleiro vai de 1 a 8.")

else:

    
    matriz[l_cavalo - 1][c_cavalo - 1] = "C"

    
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

    
    for movimento in movimentos:

        nova_linha = l_cavalo + movimento[0]
        nova_coluna = c_cavalo + movimento[1]

        
        if nova_linha >= 1 and nova_linha <= 8 and nova_coluna >= 1 and nova_coluna <= 8:

            matriz[nova_linha - 1][nova_coluna - 1] = "*"

    
    print("Tabuleiro de xadrez: ")

    for i in range(l):
        for j in range(c):
            print(matriz[i][j], end=" ")
        print()
