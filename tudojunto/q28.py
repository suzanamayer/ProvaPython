# 28. Faça um algoritmo que leia a idade de uma pessoa expressa em anos, meses e dias
# e mostre-a expressa apenas em dias. Para simplificar, considere que todos os anos
# possuam 365 dias e que todos os meses possuam 30 dias.

print("Programa para converter uma idade em anos, meses e dias para dias")
print()

# Entrada de dados
print()

anos = int(input("Informe os anos: "))

print()

meses = int(input("Informe os meses: "))

print()

dias = int(input("Informe os dias: "))

print()

# Processamento
total_dias = anos * 365 + meses * 30 + dias

# Saída de dados
print(f"Idade em dias = {total_dias}")

print()