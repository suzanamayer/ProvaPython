# 72. Implemente o que foi solicitado anteriormente na questão 30, mas utilizando uma
# função.
# (30. Construa um algoritmo para calcular a raiz de índice "n" de um número x
# qualquer. O algoritmo deve solicitar o valor de "x" e o valor de "n" e, em
# seguida, calcular a raiz utilizando a seguinte propriedade:
# raiz de índice n de x = x elevado a (1 / n))

def calcular_raiz_indice_n(x, n):
    """
    Calcula a raiz de índice n de um número x, utilizando a propriedade
    x elevado a (1 / n).
    """
    raiz = x ** (1 / n)
    return raiz


print("Programa para calcular a raiz de índice n de um número")
print()

# Entrada de dados
print()

x = float(input("Informe o valor de x: "))

print()

n = int(input("Informe o índice da raiz (n): "))

print()

# Processamento
raiz = calcular_raiz_indice_n(x, n)

# Saída de dados
print(f"Raiz de índice {n} de {x} = {raiz:.2f}")

print()