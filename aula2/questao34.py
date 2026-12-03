# Apresentação
print("Programa que informa se o cliente recebeu cashback ou não")
print()

# Entrada de dados
valor_compra = float(input("Informe o valor gasto na compra: "))
print()

# Processamento e saída
if valor_compra <= 199:
    print("O cliente não recebe cashback.")
else:
    print("O cliente recebeu R$15,00 de cashback para")
    print("usar na próxima compra")
print()