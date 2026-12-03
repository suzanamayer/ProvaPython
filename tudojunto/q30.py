# 30. Construa um algoritmo para calcular a raiz de índice "n" de um número x
# qualquer. O algoritmo deve solicitar o valor de "x" e o valor de "n" e, em
# seguida, calcular a raiz utilizando a seguinte propriedade:
# raiz de índice n de x = x elevado a (1 / n)

print("Programa para calcular a raiz de índice n de um número")
print()

# Entrada de dados
print()

x = float(input("Informe o valor de x: "))

print()

n = int(input("Informe o índice da raiz (n): "))

print()

# Processamento
raiz = x ** (1 / n)

# Saída de dados
print(f"Raiz de índice {n} de {x} = {raiz:.2f}")

print()