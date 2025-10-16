#Faça um programa calcula a área de um círculo a partir do raio

import math

raio = float(input("Digite o valor do raio:"))

area_a = raio * raio * 3.1415
area_b = raio ** 2 * 3.1415
area_c = raio ** 2 * math.pi


resultado = raio * math.pi

print("A área do círculo a partir do raio é:",resultado)
print("Area A é ",area_a)
print("Area B é", area_b)
print(f"Area C é {area_c}")



