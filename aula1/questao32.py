import math
# Apresentação
print("Programa para calcular a medida da hipotenusa")
print("de um triângulo utilizando o Teorema de Pitágoras")
print()

# Entrada de dados
adjacente = float(input("Informe a medida do cateto adjacente: "))
oposto = float(input("Informe a medida do cateto oposto: "))

# Processamento
hipotenusa = math.sqrt((adjacente ** 2) + (oposto ** 2))

# Saídas
print()
print(f"A medida da hipotenusa é de {hipotenusa:.2f}")
print()