# Apresentação
print("Programa para calcular a conta de energia elétrica")
print("com base na quantidade de energia consumida durante o mês.")
print()

# Entrada de dados
consumo = float(input("Informe a quantidade de energia consumida no mês: "))
print()

# Processamento e saídas
if consumo <= 150:
    valor_da_conta = consumo * 0.9568
    print(f"O valor da conta de energia é {valor_da_conta:.2f}")
else:
    valor_da_conta = consumo * 1.0674
    print(f"O valor da conta de energia é {valor_da_conta:.2f}")
print()