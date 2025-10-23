#As Organizações Tabajara resolveram dar um aumento de salário aos
#seus colaboradores e lhe contrataram para desenvolver o programa que
#calculará os reajustes. Faça um programa que recebe o salário de um
#colaborador e o reajuste segundo o seguinte critério, baseado no salário
#atual:
#a. salários até R$ 1.450,00 (incluindo): aumento de 20%
#b. salários entre R$ 1.451,00 e R$ 2.800,00: aumento de 15%
#c. salários entre R$ 2.800,00 e R$ 3.500,00: aumento de 10%
#d. salários de R$ 3.500,00 em diante: aumento de 5%
#Após o aumento ser realizado, informe na tela:
#e. o salário antes do reajuste;
#f. o percentual de aumento aplicado;
#g. o valor do aumento;
#h. o novo salário, após o aumento.

salario_atual = float(input("Digite o salário atual do colaborador, R$"))

percentual_aumento = 0.00
valor_aumento = 0.00
novo_salario = 0.00

if salario_atual <= 1450.00:
    percentual_aumento = 20
    valor_aumento = salario_atual * 0.20

elif salario_atual <=2800.00:
    percentual_aumento = 15
    valor_aumento = salario_atual * 0.15

elif salario_atual <=3500.00:
    percentual_aumento = 10
    valor_aumento = salario_atual * 0.10

else:
    percentual_aumento = 5
    valor_aumento = salario_atual * 0.05

novo_salario = salario_atual + valor_aumento

print(f"O salário antes era R$ {salario_atual}")
print(f"O percentual do aumento aplicado foi {percentual_aumento}%")
print(f"O valor do aumento foi de R$ {valor_aumento}")
print(f"O novo salário é R$ {novo_salario}")

