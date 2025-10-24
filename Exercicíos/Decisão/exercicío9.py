#Faça um programa que leia três números e mostre-os em ordem decrescente

n1 = int(input("Digite o primeiro número:"))
n2 = int(input("Digite o segunda número:"))
n3 = int(input("Digite o terceiro número:"))


if n1 >= n2 and n1 >= n3:
    if n2 >= n3:
        print(f"Ordem Decrescente: {n1}, {n2}, {n3}")
    else:
        print(f"Ordem Decrescente: {n1}, {n3}, {n2}")

elif n2 >= n1 and n2 >= n3:
    if n1 >= n3:
        print(f"Ordem Decrescente: {n2}, {n1}, {n3}")
    else:
        print(f"Ordem Decrescente: {n2}, {n3}, {n1}")

else:
    if n1 >= n2:
        print(f"Ordem Decrescente: {n3}, {n1}, {n2}")
    else:
        print(f"Ordem Decrescente: {n3}, {n2}, {n1}")

vetor = [n1, n2, n3]
vetor = sorted(vetor,reverse=True)



