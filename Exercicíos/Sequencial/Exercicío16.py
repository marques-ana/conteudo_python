import math

#Faça um programa para uma loja de tintas. O programa deverá pedir o
#tamanho em metros quadrados da área a ser pintada. Considere que a
#cobertura da tinta é de 1 litro para cada 3 metros quadrados e que a tinta
#é vendida em latas de 18 litros, que custam R$ 80,00. Informe ao
#usuário a quantidades de latas de tinta a serem compradas e o preço
#total.

area = float(input("Informe o tamanho da área a ser pintada em metros quadrados:"))
quantidade_tinta = math.ceil((area /3) /18)
preço = quantidade_tinta * 80

print("Para pintar",area,"mt², será necessário comprar",quantidade_tinta,"de tintas, que custa R$80,00 cada. Totalizando o valor da compra em: R$",preço)
