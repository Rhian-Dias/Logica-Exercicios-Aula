import random

l = 5
c = 5

matriz = []

for i in range(1,l+1):
    linha = []
    for j in range(1,c+1):
        linha.append(0)
    matriz.append(linha)


l_tesouro = random.randint(1,l)
c_tesouro = random.randint(1,c)

tentativas = 0
tesouro_encontrado = False

print("Jogo do Tesouro")
print("Tente encontrar o tesouro escondido se for capaz!")

while tesouro_encontrado == False:
    linha = int(input("Entre com um valor de linha entre 1 e 5: "))
    coluna = int(input("Entre com um valor de coluna entre 1 e 5: "))

    tentativas += 1

    if linha == l_tesouro and coluna == c_tesouro:
        print("Parabéns, você encontrou o tesouro!")
        tesouro_encontrado = True

    else:
        distancia = abs(linha- l_tesouro) + abs(coluna - c_tesouro)

        if distancia == 1:
            print("Muito perto!!!")

        elif distancia <= 3:
            print("Perto!")

        else:
            print("Longe...") 


print("Número de tentativas: ", tentativas)       
