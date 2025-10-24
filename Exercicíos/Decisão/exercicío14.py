#Faça um programa que lê as duas notas parciais obtidas por um aluno
#numa disciplina ao longo de um semestre, e calcule a sua média. A
#atribuição de conceitos obedece à tabela abaixo
#O algoritmo deve mostrar na tela as notas, a média, o conceito
#correspondente e a mensagem “APROVADO” se o conceito for A, B ou
#C ou “REPROVADO” se o conceito for D ou E.

nota1 = float(input("Digite a primeira nota do aluno:"))
nota2 = float(input("Digite a segunda nota do aluno:"))

media = (nota1 + nota2)/2
print(f"A primeira nota é {nota1} e a segunda nota é {nota2}")
print("A média é",media)

if media <= 4:
    print(f"A média de aproveitamento entre 0 a 4, possui conceito E, obtendo a situação de REPROVADO.")
elif media <= 6:
    print(f"A média de aproveitamento entre 4 a 6, possui conceito D, obtendo a situação de REPROVADO.")
elif media <= 7.5:
    print(f"A média de aproveitamento entre 6 a 7.5, possui conceito C, obtendo a situação de APROVADO.")
elif media <= 9:
    print(f"A média de aproveitamento entre 7.5 a 9, possui conceito B, obtendo a situação de APROVADO.")
else:
    print(f"A média de aproveitamento entre 9 a 10, possui conceito A, obtendo a situação de APROVADO.")