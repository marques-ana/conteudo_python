#Faça um programa que pergunte quanto você ganha por hora e o
#número de horas trabalhadas no mês. Calcule e mostre o total do seu
#salário no referido mês, sabendo-se que são descontados 11% para o
#Imposto de Renda, 8% para o INSS e 5% para o sindicato, faça um
#programa que nos dê:
#a. salário bruto.
#b. quanto pagou ao INSS.
#c. quanto pagou ao sindicato.
#d. o salário líquido

valor_hora = float(input("Digite o valor da hora:"))
numero_horas = float(input("Digite o número de horas trabalhadas:"))
imposto_renda = 0.11
inss = 0.08
sindicato = 0.05

salario_bruto = valor_hora * numero_horas

print("O valor do salário bruto é:",salario_bruto)

resultado_inss = salario_bruto * inss
print("O valor do inss é:",resultado_inss)

resultado_sindicato = salario_bruto * sindicato
print("O valor do sidicato é:",resultado_sindicato)

resultado_ir = salario_bruto * imposto_renda

resultado = salario_bruto - resultado_ir - resultado_inss - resultado_sindicato
print("O salário líquido é:",resultado)