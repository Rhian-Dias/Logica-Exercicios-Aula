l = int(input("entre com a qtd de linhas"))
c = int(input("entre com a qtd de colunas"))

matriz = []

for i in range(1,l+1):
    linha = []
    for j in range(1,c+1):
        linha.append(int(input("entre com os elementos")))
    matriz.append(linha)

print(matriz)
