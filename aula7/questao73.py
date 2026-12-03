import math

def calcula_temperatura_cafe(temp_cafeteira, temp_ambiente, tempo):
    ''' Calcula a temperatura do café em um instante i,
    com base na temperatura da cafeteira, na temperatura
    ambiente e no tempo decorrido. '''
    temp_cafe = (temp_cafeteira - temp_ambiente) * math.exp(-0.08 * tempo) + temp_ambiente
    return temp_cafe

print("Programa para calcular a temperatura do café")
print()

temp_ambiente = float(input("Informe a temperatura ambiente: "))
print()
temp_cafeteira = float(input("Informe a temperatura do café saindo da cafeteira: "))
print()
tempo_parado = float(input("Informe quanto tempo o café ficou parado: "))

temp_cafe = calcula_temperatura_cafe(temp_cafeteira, temp_ambiente, tempo_parado)
print()

print(f"A temperatura do café é {temp_cafe:.2f}")
print()