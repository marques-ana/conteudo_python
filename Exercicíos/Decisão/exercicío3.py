#Faça um programa que recebe a informação de sexo da pessoa, e em seguida informa se
#é Masculino, Feminino, ou Outros, sendo que o usuário precisa digitar M para Masculino e F para Feminino.

print("M - Masculino | F - Feminino | O - Outros")
sexo = input("Digite a letra correspondente ao seu sexo:")

if sexo == "M" or sexo == "m":
    print("Você é do sexo Masculino")
elif sexo == "F" or sexo == "f":
    print("Você é do sexo Feminino")
else:
    print("Você é do sexo Outros")

match sexo:
    case "M":
        print("Sexo Masculino")
    case "m":
        print("Sexo Masculino")
    case "F":
        print("Sexo Feminino")
    case "f":
        print("Sexo Feminino")
    case _:
        print("Indefinido")

