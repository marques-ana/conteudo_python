#Faça um programa que peça os 3 lados de um triângulo. O programa
#deverá informar se os valores podem ser um triângulo. Indique, caso os
#lados formem um triângulo, se o mesmo é: equilátero, isósceles ou escaleno.
#Dicas:
#a. Três lados formam um triângulo quando a soma de quaisquer dois
#lados for maior que o terceiro;
#b. Triângulo Equilátero: três lados iguais;
#c. Triângulo Isósceles: quaisquer dois lados iguais;
#d. Triângulo Escaleno: três lados diferentes;

lado_a = float(input("Digite o comprimento do primeiro lado (A): "))
lado_b = float(input("Digite o comprimento do segundo lado (B): "))
lado_c = float(input("Digite o comprimento do terceiro lado (C): "))

if (lado_a + lado_b > lado_c) and  (lado_a + lado_c > lado_b) and  (lado_b + lado_c > lado_a):
    print(f"Os valores {lado_a}, {lado_b} e {lado_c} PODEM formar um triângulo.")

    if lado_a == lado_b and lado_b == lado_c:
        print("CLASSIFICAÇÃO: Triângulo EQUILÁTERO.")
    elif lado_a != lado_b and lado_a != lado_c and lado_b != lado_c:
        print("CLASSIFICAÇÃO: Triângulo ESCALENO.")
    else:
        print("CLASSIFICAÇÃO: Triângulo ISÓSCELES.")
else:
    print(f"\nOs valores {lado_a}, {lado_b} e {lado_c} NÃO podem formar um triângulo.")
    print("Motivo: A soma de dois lados não é maior que o terceiro lado.")