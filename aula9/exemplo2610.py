print("Programa para somar 8 valores")
print("com lista")
print()

valores = [0] * 8

for i in range(len(valores)):
    valores [i] = int(input(f"Informe {i + 1}o valor: "))

soma = 0
for elemento in valores:
    soma += valores[elemento]

print()
print(f"O somatório dos valores é: {soma}")