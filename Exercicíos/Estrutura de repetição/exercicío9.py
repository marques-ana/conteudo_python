valor = int(input("Digite o valor entre 1 e 10:"))
while valor < 1 or valor > 10:
    print("Valor inválido, ele precisa ser entre 1 e 10")
    valor = int(input("Digite o valor entre 1 e 10:"))

print(f"#### Tabuada do número {valor} ####")
for multiplicador in range(0,11):
    resultado = valor * multiplicador
    print(f"{valor} x {multiplicador} = {resultado}")
