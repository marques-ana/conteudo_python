#Faça um programa para a leitura de duas notas parciais de um aluno. O
#programa deve calcular a média alcançada por aluno e apresentar:
#a. A mensagem "Aprovado", se a média alcançada for maior ou
#igual a sete;
#b. A mensagem "Reprovado", se a média for menor do que sete;
#c. A mensagem "Aluno Destaque", se a média for igual a dez.

nota1 = float(input("Digite a primeira nota do aluno:"))
nota2 = float(input("Digite a segunda nota do aluno:"))

media = (nota1 + nota2)/2
print("A média é",media)

if media == 10:
    print("Aluno destaque, aprovado!")
elif media >= 7:
    print("Aprovado!")
else:
    print("Reprovado!")

