# 43. Questão:
# b. No Brasil, para poder votar em uma eleição, uma pessoa deve ter 16 anos ou mais.
# Construa um algoritmo que permita identificar se uma pessoa já pode votar. O
# algoritmo deve solicitar o ano de nascimento dessa pessoa, calcular a sua idade
# (calculando 2026 menos o ano informado como ano de nascimento) e mostrar uma
# mensagem que indica se a pessoa pode votar ou se não pode votar.

print("Programa para verificar se a pessoa pode votar")
print()

# Entrada de dados
print()

ano_nascimento = int(input("Informe o ano de nascimento: "))

print()

# Processamento
idade = 2026 - ano_nascimento

# Saída de dados
if idade >= 16:
    print("A pessoa pode votar")
else:
    print("A pessoa não pode votar")

print()