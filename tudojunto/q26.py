# 26. "Pés" é uma unidade de medida comumente utilizada na indústria de aviação para
# medição de altitude. Sabendo disso, faça um algoritmo que auxilie um piloto
# iniciante, ainda não familiarizado com essa unidade, a converter uma medida em
# pés para uma medida em metros. A fórmula para fazer essa conversão pode ser
# observada a seguir:
# distancia_metros = distancia_pes / 3,280840

print("Programa para converter uma medida de pés para metros")
print()

# Entrada de dados
print()

distancia_pes = float(input("Informe a medida em pés: "))

print()

# Processamento
distancia_metros = distancia_pes / 3.280840

# Saída de dados
print(f"Distância = {distancia_metros:.2f} metros")

print()