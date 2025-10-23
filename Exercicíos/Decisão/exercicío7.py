#Faça um programa que leia três números e mostre o maior e o menor deles

numero1 = float(input("Digite qualquer número:"))
numero2 = float(input("Digite qualquer número:"))
numero3 = float(input("Digite qualquer número:"))

if numero1 >= numero2 and numero1 >= numero3:
    print(f"O maior é o {numero1}")
elif numero2 >= numero1 and numero2 >= numero3:
    print(f"O maior é o {numero2}")
else:
    print(f"O maior é o {numero3}")

if numero1 <= numero2 and numero1 <= numero3:
    print(f"O menor é o {numero1}")
elif numero2 <= numero1 and numero2 <= numero3:
    print(f"O menor é o {numero2}")
else:
    print(f"O menor é o {numero3}")