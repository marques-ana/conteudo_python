#Faça um programa que solicite dois números inteiros e um número real,
#e a partir deles faça:
#a. O produto do dobro do primeiro com a metade do segundo
#b. A soma do triplo do terceiro com o primeiro
#c. O segundo elevado ao cubo

valorN1 = int(input("Digite o primeiro número inteiro:"))
valorN2 = int(input("Digite o segundo número inteiro:"))
valorR1 = float(input("Digite o número real:"))

resultado1 = (valorN1 * 2) * (valorN2/2)
print("O produto do drobro do primeiro com a metade do segunto é:",resultado1)

resultado2 = (3 * valorR1) + valorN1
print("A soma do triplo do tereiro com o primeiro é: ",resultado2)

resultado3 = valorN2 ** 3
print("O segundo elevado ao cubo é: ",resultado3)
