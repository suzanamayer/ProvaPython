# Apresentação
print()
print("Programa para avaliar se a temperatura da água")
print("está boa para fazer um chimarrão")
print()

# Entrada de dados
temperatura = float(input("Informe a temperatura da água: "))
print()

# Processamento e saída de dados
if temperatura <= 64:
    print("A água está muito fria")
if temperatura >= 65 and temperatura <= 76:
    print("A água está boa")
if temperatura >= 77:
    print("A água está muito quente")
print()