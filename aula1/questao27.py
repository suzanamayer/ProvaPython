# Apresentação
print("Programa para converter uma distância em quilômetros")
print("para milhas terrestres e milhas náuticas/aéreas")
print()

# Entrada de dados
q = float(input("Informe a distância em quilômetros: "))

# Processamento
mt = q / 1.609344
mna = q / 1.852

# Saída de dados
print()
print(f"A distância em milhas terrestres é de {mt:.2f}")
print()
print(f"A distância em milhas náuticas/aéreas é de {mna:.2f}")
print()
