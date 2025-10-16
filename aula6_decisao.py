nota1 = 5
nota2 = 2
nota3 = 2
nota4 = 4

media = (nota1 + nota2 + nota3 + nota4)/4
print(f"Média {media}")

if media >= 7:
    print("Parabéns, você foi aprovado.")
elif media >= 6.5:
    print("Cuidado, você passsou pelo conselho.")
elif media >= 2.5:
    print("Você está em exame!!!")
else:
    print("Poxa, você foi reprovado.")