# Leia 10 números inteiros e armazene-os em uma lista.
# Mostre a soma dos pares e a soma dos ímpares separadamente.
# Exemplo: [2, 3, 4, 5] → pares = 6, ímpares = 8.

numeros = []
limite = 10
numeroagora = 1
pares = []
impares = []
pedirnum1 = int(input(f"Digite o número {numeroagora}: "))

while numeroagora < limite:
    pedirnum1 = int(input(f"Digite o número {numeroagora+1}: "))
    numeroagora += 1
    numeros.append(pedirnum1)
    if numeroagora == 10:
        break
    if pedirnum1 % 2 == 0:
        pares.append(pedirnum1)
    else:
        impares.append(pedirnum1)

print(f"{numeros} ->  pares = {sum(pares)}, ímpares = {sum(impares)}")






