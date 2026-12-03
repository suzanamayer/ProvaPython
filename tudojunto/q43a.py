# 43. Questão:
# a. Um cinema está exibindo um filme que apenas pode ser assistido por pessoas com
# 16 anos ou mais. Construa um algoritmo para auxiliar o atendente a identificar se
# uma pessoa já pode assistir a esse filme. O algoritmo deve solicitar o ano de
# nascimento dessa pessoa, calcular a sua idade (calculando 2026 menos o ano
# informado como ano de nascimento) e mostrar uma mensagem que indica se a pessoa
# pode assistir o filme ou se ela não pode assistir o filme.

print("Programa para verificar se a pessoa pode assistir ao filme")
print()

# Entrada de dados
print()

ano_nascimento = int(input("Informe o ano de nascimento: "))

print()

# Processamento
idade = 2026 - ano_nascimento

# Saída de dados
if idade >= 16:
    print("A pessoa pode assistir ao filme")
else:
    print("A pessoa não pode assistir ao filme")

print()