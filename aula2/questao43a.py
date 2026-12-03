# Apresentação
print("Programa para verificar se uma pessoa pode")
print("ou não assistir ao filme que está sendo exibido.")
print()

# Entrada de dados
ano = int(input("Informe o ano de nascimento da pessoa: "))
print()

# Processamento
idade = 2026 - ano

# Saída de dados
if idade >= 16:
    print("A pessoa pode assistir o filme.")
else:
    print("A pessoa NÃO pode assistir o filme.")
print()