pop_A = float(input("Digite a população da cidade A:"))
while pop_A < 0:
    print("População inválida, precisa ser maior que 0")
    pop_A = float(input("Digite a população da cidade A:"))

pop_B = float(input("Digite a população da cidade B:"))
while pop_B < 0:
    print("População inválida, precisa ser maior que 0")
    pop_B = float(input("Digite a população da cidade B:"))

taxa_A = float(input("Digite a taxa anual de crescimento em percentual da cidade A:"))
while taxa_A < 0:
    print("Taxa inválida, precisa ser maior que 0")
    taxa_A = float(input("Digite a taxa anual de crescimento em percentual da cidade A:"))


taxa_B = float(input("Digite a taxa anual de crescimento em percentual da cidade B:"))
while taxa_B < 0:
    print("Taxa inválida, precisa ser maior que 0")
    taxa_B = float(input("Digite a taxa anual de crescimento em percentual da cidade B:"))

anos = 0

while pop_A < pop_B:
    pop_A = pop_A * (taxa_A / 100 + 1)
    pop_B = pop_B * (taxa_B / 100 + 1)
    anos = anos + 1

print(f"Anos necessários: {anos} anos")
print(f"População A após {anos} anos: {int(pop_A)} habitantes")
print(f"População B após {anos} anos: {int(pop_B)} habitantes")