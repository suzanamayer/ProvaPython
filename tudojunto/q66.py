# 66. Faça um algoritmo para calcular o fatorial de um número inteiro utilizando
# laços de repetição. O fatorial é calculado multiplicando-se o número fornecido por
# todos os números inteiros menores que ele, conforme exemplo abaixo. Obs: números
# negativos não possuem fatorial e, assim, deve-se mostrar uma mensagem que alerte
# sobre isso caso o usuário informe um número negativo.
# 5! = 5 * 4 * 3 * 2 * 1 = 120
# 1! = 1
# 0! = 1

print("Programa para calcular o fatorial de um número")
print()

# Entrada de dados
print()

numero = int(input("Informe um número inteiro: "))

print()

# Processamento
fatorial = 1
for i in range(2, numero + 1):
    fatorial *= i

# Saída de dados
if numero < 0:
    print("Números negativos não possuem fatorial")
else:
    print(f"{numero}! = {fatorial}")

print()