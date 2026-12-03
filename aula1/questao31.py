import math
# Apresentação
print("Programa para auxiliar um engenheiro de comunicação")
print("a determinar qual a distância máxima que uma antena")
print("seria capaz de cobrir, em condições ideais, conhecendo-se")
print("a sua altura")
print()

# Entrada de dados e processamento
altura = float(input("Informe a altura: "))
horizonte = 4.12 * math.sqrt(altura)

# Saída de dados
print()
print(f"A medida do horizonte é de {horizonte:.2f}")
print()