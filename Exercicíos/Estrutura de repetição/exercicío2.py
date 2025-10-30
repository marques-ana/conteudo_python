nome = input("Digite o seu nome:")
while len(nome) <3:
    print(f"Nome inválido, precisa ter mais de 3 caracteres")
    nome = input(f"Digite o seu nome: ")

idade = int(input("Digite a sua idade:"))
while idade < 0 or idade > 150:
    print(f"Idade inválida, precisa ser entre 0 e 150")
    idade = int(input("Digite a sua idade:"))

salario = float(input("Digite o seu salario:"))
while salario < 0:
    print("Salario inválido, precisa ser maior que 0")
    salario = float(input("Digite o seu salario:"))

print("S - Solteiro | C - Casado | v - Viuvo | D - Divorciado")
estado_civil = input("Digite seu estado civil: ").lower()

while estado_civil != 's' and estado_civil != 'c' and estado_civil != 'v' and estado_civil != 'd':
    print("Opção inválida, digite de acordo com as opções disponiveis")
    print("S - Solteiro | C - Casado | v - Viuvo | D - Divorciado")
    estado_civil = input("Digite seu estado civil: ").lower()

print(F"Você é o(a) {nome}, tem {idade} anos, recebe R$ {salario} de salario e seu estado cível é {estado_civil}")
