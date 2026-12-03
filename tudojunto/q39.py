# 39. Uma loja fornece 2 meios de pagamento aos seus clientes: dinheiro ou cartão.
# Clientes que optem por pagar suas compras em dinheiro recebem 3% de desconto.
# Construa um algoritmo que solicite o valor de uma compra e o meio de pagamento (que
# pode ser 1 = dinheiro ou 2 = cartão). Apresente o valor final a ser pago, já com o
# desconto (caso aplicável).

print("Programa para calcular o valor final de uma compra")
print()

# Entrada de dados
print()

valor_compra = float(input("Informe o valor da compra: R$ "))

print()

meio_pagamento = int(input("Informe o meio de pagamento (1 = dinheiro, 2 = cartão): "))

print()

# Processamento
valor_final = valor_compra
if meio_pagamento == 1:
    valor_final = valor_compra * 0.97

# Saída de dados
if meio_pagamento == 1 or meio_pagamento == 2:
    print(f"Valor final a pagar = R$ {valor_final:.2f}")
else:
    print("Meio de pagamento inválido")

print()