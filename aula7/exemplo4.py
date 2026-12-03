import math

def hipotenusa_triangulo(cateto_oposto, cateto_adjacente):
    ''' Calcula a medida da hipotenusa de um triângulo
    com base na medida dos catetos. '''
    r = math.sqrt(cateto_oposto ** 2 + cateto_adjacente ** 2)
    return r

print("Programa para calcular a hipotenusa de um triângulo")
print()

adjacente = float(input("Informe a medida do cateto adjacente: "))
print()
oposto = float(input("Informe a medida do cateto oposto: "))

hipotenusa = hipotenusa_triangulo(oposto, adjacente)
print()

print(f"A medida da hipotenusa é {hipotenusa:.2f}")