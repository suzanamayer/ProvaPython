# Apresentação
print("Programa para fazer um cálculo")
print()

# Entradas
a = float(input("Informe o 1o valor: "))
b = float(input("Informe o 2o valor: "))

# Processamento e saídas
if b == 0:
    print("Impossível fazer divisão por zero")
else:
    c = a / b

    print()
    print(f"Resultado = {c:.2f}")
    print()