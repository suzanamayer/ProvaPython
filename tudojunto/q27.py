# 27. Construa um algoritmo que solicita uma distância em quilômetros e que apresente
# o valor convertido para milhas. Como existem 2 variações da unidade "milhas",
# converta o valor informado pelo usuário tanto para milhas terrestres quanto para
# milhas náuticas/aéreas. As fórmulas para fazer esses dois cálculos encontram-se a
# seguir:
# distancia_milhas_terrestres = distancia_km / 1,609344
# distancia_milhas_nauticas = distancia_km / 1,852
# Apresente o resultado com 5 casas decimais.

print("Programa para converter quilômetros em milhas")
print()

# Entrada de dados
print()

distancia_km = float(input("Informe a distância em quilômetros: "))

print()

# Processamento
milhas_terrestres = distancia_km / 1.609344
milhas_nauticas = distancia_km / 1.852

# Saída de dados
print(f"Milhas terrestres = {milhas_terrestres:.5f}")
print(f"Milhas náuticas/aéreas = {milhas_nauticas:.5f}")

print()