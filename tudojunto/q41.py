# 41. Um provedor de acesso à internet disponibiliza aos seus clientes um plano com
# mensalidade de R$55,00 e uma franquia de 100GB/mês. Caso o cliente ultrapasse essa
# quantidade, é cobrado o valor de R$5,00 por GB que ultrapassou a franquia.
# Construa um algoritmo para auxiliar o provedor a calcular a conta mensal de um
# cliente desse plano. Para isso, solicite o valor consumido e apresente, ao final, o
# valor total a ser pago.

print("Programa para calcular a conta mensal do plano de internet")
print()

# Entrada de dados
print()

consumo = float(input("Informe o consumo do mês em GB: "))

print()

# Processamento
valor_total = 55
if consumo > 100:
    valor_total = 55 + (consumo - 100) * 5

# Saída de dados
print(f"Valor total a pagar = R$ {valor_total:.2f}")

print()