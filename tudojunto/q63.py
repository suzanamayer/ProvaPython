# 63. Utilizando uma estrutura de repetição, faça um algoritmo que solicite o valor
# de "x" e que calcule os primeiros 30 termos da série abaixo:
# s = x/1 + x/2 + x/3 + ... + x/28 + x/29 + x/30

print("Programa para calcular a soma dos 30 primeiros termos de uma série")
print()

# Entrada de dados
print()

x = float(input("Informe o valor de x: "))

print()

# Processamento
soma = 0
for termo in range(1, 31):
    soma += x / termo

# Saída de dados
print(f"Soma dos 30 primeiros termos = {soma:.2f}")

print()