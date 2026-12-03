# 64. Faça um algoritmo que solicite números inteiros continuamente para o usuário. O
# programa deve solicitar valores até o usuário informar o valor 0. Quando o usuário
# informar o valor 0, o programa deve apresentar a soma dos valores informados.

print("Programa para somar números informados até o usuário digitar 0")
print()

# Entrada de dados
print()

numero = int(input("Informe um número (0 para encerrar): "))

print()

# Processamento
soma = 0
while numero != 0:
    soma += numero
    numero = int(input("Informe um número (0 para encerrar): "))
    print()

# Saída de dados
print(f"Soma dos valores informados = {soma}")

print()