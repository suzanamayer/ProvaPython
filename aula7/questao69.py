def calcula_inverso(numero):
    ''' Calcula o inverso de um número. '''
    inverso = 1 / numero
    return inverso

print("Programa para calcular o inverso de 4 números")
print()

n1 = float(input("Informe o 1o número: "))
print()
n2 = float(input("Informe o 2o número: "))
print()
n3 = float(input("Informe o 3o número: "))
print()
n4 = float(input("Informe o 4o número: "))

inverso1 = calcula_inverso(n1)
inverso2 = calcula_inverso(n2)
inverso3 = calcula_inverso(n3)
inverso4 = calcula_inverso(n4)
print()

print(f"O inverso do 1o número é {inverso1:.2f}")
print(f"O inverso do 2o número é {inverso2:.2f}")
print(f"O inverso do 3o número é {inverso3:.2f}")
print(f"O inverso do 4o número é {inverso4:.2f}")