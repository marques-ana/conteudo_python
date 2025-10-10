#Faça um programa que peça o tamanho de um arquivo para download
#(em MB) e a velocidade de um link de Internet (em Mbps), calcule e
#informe o tempo aproximado de download do arquivo usando este link
#(em minutos).

tamanho_arquivoMB = float(input("Informe o tamanho do arquivo para download em MB:"))
velocidade_linkMbps = float(input("Informe a velocidade do link de internet em Mbps:"))

conversao_arquivo = tamanho_arquivoMB * 8
print("A conversão do arquivo de",tamanho_arquivoMB,"MB, para Megabits (Mb) é:",conversao_arquivo)

calculo_segundos = conversao_arquivo / velocidade_linkMbps
print("O tempo em segundo é:",calculo_segundos)
calculo_minuto = calculo_segundos /60
print("O tamanho do arquivo é",tamanho_arquivoMB,"(em MB) e a velocidade de um link de internet é:", velocidade_linkMbps,"(em Mbps).O tempo de dowload do arquivo em minutos é:",calculo_minuto)
