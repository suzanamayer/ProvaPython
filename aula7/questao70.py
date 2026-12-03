def dobro_menos_um(numero):
    ''' Calcula o dobro de um número, menos 1. '''
    resultado = numero * 2 - 1
    return resultado

print("Programa para calcular o dobro menos 1 de dois números")
print()

n1 = int(input("Informe o 1o número inteiro: "))
print()
n2 = int(input("Informe o 2o número inteiro: "))

resultado1 = dobro_menos_um(n1)
resultado2 = dobro_menos_um(n2)
print()

print(f"O dobro menos 1 do 1o número é {resultado1}")
print(f"O dobro menos 1 do 2o número é {resultado2}")