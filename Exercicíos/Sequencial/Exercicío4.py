#- Faça um programa que solicite 4 notas bimestrais e calcule a média,
#mostrando o resultado na tela

nota1 = float(input("Digite a nota 1: "))
nota2 = float(input("Digite a nota 2: "))
nota3 = float(input("Digite a nota 3: "))
nota4 = float(input("Digite a nota 4: "))

soma = nota1 + nota2 + nota3 + nota4
media = soma/4
print("A media é",media)