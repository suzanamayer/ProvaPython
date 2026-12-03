# 40. Faça um algoritmo que solicite um número inteiro. Verifique se o número
# informado é par. Apresente "O número é par" ou "O número é ímpar", conforme o
# resultado dessa análise.
# Dica: antes de resolver essa questão, procure pelo termo "O operador % (módulo)" no
# link a seguir e leia os parágrafos encontrados.
# https://docs.python.org/pt-br/3.13/reference/expressions.html

print("Programa para verificar se um número é par ou ímpar")
print()

# Entrada de dados
print()

numero = int(input("Informe um número inteiro: "))

print()

# Processamento
# Saída de dados
if numero % 2 == 0:
    print("O número é par")
else:
    print("O número é ímpar")

print()