# 25. Construa um algoritmo para auxiliar na conversão de uma velocidade, de km/h
# para m/s.
# velocidade_m/s = velocidade_km/h / 3,6

print("Programa para converter velocidade de km/h para m/s")
print()

# Entrada de dados
print()

velocidade_kmh = float(input("Informe a velocidade em km/h: "))

print()

# Processamento
velocidade_ms = velocidade_kmh / 3.6

# Saída de dados
print(f"Velocidade = {velocidade_ms:.2f} m/s")

print()