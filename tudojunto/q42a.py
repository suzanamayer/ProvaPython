# 42. Questão:
# a. A concessionária de energia elétrica de uma região calcula o valor da conta de
# energia elétrica com base na quantidade de energia consumida durante o mês. Como
# forma de incentivo à redução do consumo, clientes que consomem 150kWh ou menos no
# mês se encaixam em uma tarifa mais baixa, enquanto clientes que consomem mais do
# que isso pagam a tarifa normal.
# Construa um algoritmo que solicite a quantidade de energia consumida durante o mês
# e que calcule o valor da conta de energia, considerando que o cálculo do valor é
# feito conforme as equações a seguir:
# Para clientes que consumiram 150kWh ou menos: valor_da_conta = consumo * 0,9568
# Demais clientes: valor_da_conta = consumo * 1,0674

print("Programa para calcular a conta de energia elétrica")
print()

# Entrada de dados
print()

consumo = float(input("Informe o consumo do mês em kWh: "))

print()

# Processamento
if consumo <= 150:
    valor_da_conta = consumo * 0.9568
else:
    valor_da_conta = consumo * 1.0674

# Saída de dados
print(f"Valor da conta de energia = R$ {valor_da_conta:.2f}")

print()