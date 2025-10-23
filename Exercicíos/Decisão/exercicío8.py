#Faça um programa que pergunte o preço de três produtos e informe qual
#produto você deve comprar, sabendo que a decisão é sempre pelo mais barato

preço1 = float(input("Digite o preço do produto 1:"))
preço2 = float(input("Digite o preço do produto 2:"))
preço3 = float(input("Digite o preço do produto 3:"))

if preço1 <= preço2 and preço1 <= preço3:
    print(f"O produto que deve comprar é o de valor R$ {preço1}")
elif preço2 <= preço2 and preço2 <= preço3:
    print(f"O produto que deve comprar é o de valor R$ {preço2}")
else:
    print(f"O produto que deve comprar é o de valor R$ {preço3}")