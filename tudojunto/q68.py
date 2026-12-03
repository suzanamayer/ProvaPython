# 68. Faça um algoritmo que solicite duas temperaturas em graus Celsius e converta
# elas para a temperatura equivalente em graus Fahrenheit. Faça o cálculo em uma
# função.
# F = (9 * C + 160) / 5

def celsius_para_fahrenheit(celsius):
    """
    Converte uma temperatura em graus Celsius para a temperatura equivalente em
    graus Fahrenheit.
    """
    fahrenheit = (9 * celsius + 160) / 5
    return fahrenheit


print("Programa para converter temperaturas de Celsius para Fahrenheit")
print()

# Entrada de dados
print()

temperatura1 = float(input("Informe a primeira temperatura em °C: "))

print()

temperatura2 = float(input("Informe a segunda temperatura em °C: "))

print()

# Processamento
fahrenheit1 = celsius_para_fahrenheit(temperatura1)
fahrenheit2 = celsius_para_fahrenheit(temperatura2)

# Saída de dados
print(f"{temperatura1:.2f} °C = {fahrenheit1:.2f} °F")
print(f"{temperatura2:.2f} °C = {fahrenheit2:.2f} °F")

print()