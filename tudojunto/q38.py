# 38. "Sua idade, seu desconto!". Esse é o slogan da promoção feita por uma loja. A
# cada compra, o cliente receberá a sua idade como desconto na sua compra, com um
# limite máximo de 45% de desconto. Sabendo disso, construa um algoritmo que solicite
# o valor da compra do cliente e a sua idade e, com base nisso, calcule o valor final
# a pagar.

print("Programa para calcular o valor final da promoção 'Sua idade, seu desconto!'")
print()

# Entrada de dados
print()

valor_compra = float(input("Informe o valor da compra: R$ "))

print()

idade = int(input("Informe a idade do cliente: "))

print()

# Processamento
if idade > 45:
    desconto = 45
else:
    desconto = idade

valor_final = valor_compra - valor_compra * desconto / 100

# Saída de dados
print(f"Desconto aplicado = {desconto}%")
print(f"Valor final a pagar = R$ {valor_final:.2f}")

print()