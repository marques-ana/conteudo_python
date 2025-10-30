pop_A = 80000
pop_B = 200000

taxa_A = 1.03
taxa_B = 1.015

anos = 0

while pop_A < pop_B:
    pop_A = pop_A * taxa_A
    pop_B = pop_B * taxa_B
    anos = anos + 1

print(f"Anos necessários: {anos} anos")
print(f"População A após {anos} anos: {int(pop_A)} habitantes")
print(f"População B após {anos} anos: {int(pop_B)} habitantes")

