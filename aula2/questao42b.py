# Apresentação
print("Programa para calcular a conta de água")
print("com base na quantidade de água consumida durante o mês.")
print()

# Entrada de dados
consumo = float(input("Informe a quantidade de água consumida no mês: "))
print()

# Processamento e saídas
if consumo <= 12000:
    valor_da_conta = consumo * 0.0052
    print(f"O valor da conta de água é {valor_da_conta:.2f}")
else:
    valor_da_conta = consumo * 0.0073
    print(f"O valor da conta de água é {valor_da_conta:.2f}")
print()