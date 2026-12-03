# 42. Questão:
# b. A concessionária de água de uma região calcula o valor da conta de água com base
# na quantidade de litros consumidos durante o mês. Como forma de incentivo à redução
# do consumo, clientes que consomem 12000 litros ou menos no mês se encaixam em uma
# tarifa mais baixa, enquanto clientes que consomem mais do que isso pagam a tarifa
# normal.
# Construa um algoritmo que solicite a quantidade de litros de água consumidos
# durante o mês e que calcule o valor da conta de água, considerando que o cálculo do
# valor é feito conforme as equações a seguir:
# Para clientes que consumiram 12000 litros ou menos: valor_da_conta = consumo * 0,0052
# Demais clientes: valor_da_conta = consumo * 0,0073

print("Programa para calcular a conta de água")
print()

# Entrada de dados
print()

consumo = float(input("Informe o consumo do mês em litros: "))

print()

# Processamento
if consumo <= 12000:
    valor_da_conta = consumo * 0.0052
else:
    valor_da_conta = consumo * 0.0073

# Saída de dados
print(f"Valor da conta de água = R$ {valor_da_conta:.2f}")

print()