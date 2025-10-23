#Faça um programa para o cálculo de uma folha de pagamento, sabendo
#que os descontos são do Imposto de Renda, que depende do salário
#bruto (conforme tabela abaixo) e 3% para o Sindicato e que o FGTS
#corresponde a 11% do Salário Bruto, mas não é descontado (é a
#empresa que deposita). O Salário Líquido corresponde ao Salário Bruto
#menos os descontos. O programa deverá pedir ao usuário o valor da sua
#hora e a quantidade de horas trabalhadas no mês.
#Desconto do IR: - Salário Bruto até 900 (inclusive) - isento - Salário
#Bruto até 1500 (inclusive) - desconto de 5% - Salário Bruto até 2500
#(inclusive) - desconto de 10% - Salário Bruto acima de 2500 - desconto
#de 20%
#Imprima na tela as informações, dispostas conforme o exemplo abaixo.
#No exemplo o valor da hora é R$5,00 e a quantidade de hora é 220.


valor_hora = int(input("Digite o valor da sua hora:"))
numero_horas = float(input("Digite o número de horas trabalhadas:"))

salario_bruto = valor_hora * numero_horas
inss = 10
percentual_FGTS = 0.11
percentual_sindicato = 3
percentual_IR = 0.00

if salario_bruto <= 900:
    percentual_IR = 0
    valor_IR = salario_bruto * 0.00

elif salario_bruto <= 1500:
    percentual_IR = 5
    valor_IR = salario_bruto * 0.05

elif salario_bruto <= 2500:
    percentual_IR = 10
    valor_IR = salario_bruto * 0.10

else:
    percentual_IR = 20
    valor_IR = salario_bruto * 0.20

valor_inss = salario_bruto * 0.10
valor_FGTS = salario_bruto * 0.11
valor_sindicato = salario_bruto * 0.03

Total_desconto =  valor_IR + valor_inss + valor_sindicato
salario_liquido = salario_bruto - Total_desconto

print(f"Salário Bruto:({valor_hora} * {numero_horas})   :R$ {salario_bruto}")
print(f"(-) IR ({percentual_IR}%)                       :R$ {valor_IR}")
print(f"(-) INSS ({inss}%)                              :R$ {valor_inss}")
print(f"(-) sindicato ({percentual_sindicato}%)         :R$ {valor_sindicato}")
print(f"FGTS (11%)                                      :R$ {valor_FGTS}")
print(f"Total de descontos                              :R$ {Total_desconto}")
print(f"Salário liquido                                 :R$ {salario_liquido}")




