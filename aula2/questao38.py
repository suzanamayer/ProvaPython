# Apresentação
print("Programa para calcular o desconto no pagamento")
print("dependendo da idade do cliente")
print()

# Entrada de dados
valor_compra = float(input("Digite o valor total da compra: "))
idade = int(input("Digite a idade do cliente: "))

# Definindo o percentual de desconto
if idade > 45:
    desconto = 45
else:
    desconto = idade

# Processamento
valor_desconto = valor_compra * (desconto / 100)
valor_final = valor_compra - valor_desconto

# Saída de dados
print()
print(f"Valor do desconto: R$ {valor_desconto:.2f}")
print(f"Valor final a pagar: R$ {valor_final:.2f}")
print()