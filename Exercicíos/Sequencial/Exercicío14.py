#João, um pescador, comprou um microcomputador para controlar o
#rendimento diário de seu trabalho. Toda vez que ele traz um peso de
#peixes maior que o estabelecido pelo regulamento de pesca do estado
#de São Paulo (50 quilos) deve pagar uma multa de R$ 4,00 por quilo
#excedente. João precisa que você faça um programa que leia a variável
#peso (peso de peixes) e calcule o excesso. Gravar na variável excesso a
#quantidade de quilos além do limite e na variável multa o valor da multa
#que João deverá pagar. Imprima os dados do programa com as
#mensagens adequadas.

#facilitando para manutenção, caso alterar os dados do regulamento
peixe_kg = float(input("Digite a quantidade de kg de peixe:"))
resultado = (peixe_kg - 50) * 4

print("O valor da multa por excesso é:",resultado)

#Com estrutura de decisão

limite_peso = 50
multa_kg = 4.00

peso_pescado = float(input("Quantos kg de peixe você pescou?"))
excedente = peso_pescado - limite_peso

valor_multa = excedente * multa_kg
print(f"O excedente é {excedente} kg e o valor da multa é R$ {valor_multa}")

#Sem estrutura de decisão

if peso_pescado > limite_peso:
    excedente = peso_pescado - limite_peso
    valor_multa = excedente * multa_kg
    print(f"O excedente é `{excedente}kg e o valor da multa é R${valor_multa}")
else:
    print(f"Não excedeu o limite de {limite_peso}")
