# Apresentação
print("Programa para verificar se uma pessoa pode")
print("ou não votar nas eleições deste ano.")
print()

# Entrada de dados
ano = int(input("Informe o ano de nascimento da pessoa: "))
print()

# Processamento
idade = 2026 - ano

# Saída de dados
if idade >= 16:
    print("A pessoa pode votar.")
else:
    print("A pessoa NÃO pode votar.")
print()