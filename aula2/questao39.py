# Apresentação
print("Programa para verificar o valor a ser pago em uma")
print("compra dependendo do meio de pagamento utilizado")
print()

# Entrada de dados
print("Informe o meio de pagamento utilizado")
print()
print("Para cartão: digite 1")
print("Para dinheiro: digite 2")
meio_de_pagamento = int(input("Digite 1 ou 2: "))
print()
valor_compra = float(input("Informe o valor da compra: "))

# Processamento e saídas
if meio_de_pagamento == 1:
    print(f"O valor da compra é de R$ {valor_compra:.2f}")
if meio_de_pagamento == 2:
    valor_desconto = valor_compra * (3 / 100)
    valor_final = valor_compra - valor_desconto
    print(f"O valor da compra é de R$ {valor_final:.2f}")
print()