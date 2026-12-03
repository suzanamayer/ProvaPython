import math
# Apresentação
print("Programa para calcular a área da superfície de um cone")
print()

# Entrada de dados
raio = float(input("Informe a medida do raio da base: "))
geratriz = float(input("Informe a medida da geratriz: "))

# Processamento
areasuperficie = math.pi * raio * geratriz + math.pi * raio**2

# Saída de dados
print()
print(f"A área da superfície do cone é de {areasuperficie:.5f}")
print()