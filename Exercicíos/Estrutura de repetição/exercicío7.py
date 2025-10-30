numero1 = int(input("Digite um numero inteiro: "))
numero2 = int(input("Digite outro numero inteiro: "))

inicio = min(numero1, numero2)
fim = max(numero1, numero2)


print(f"Números inteiros no intervalo são:")
for numero_atual in range(inicio, fim + 1):
    print(numero_atual, end=" ")