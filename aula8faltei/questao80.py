import math

def calcula_raiz_quadrada(numero):
    ''' Calcula a raiz quadrada de um número. '''
    raiz = math.sqrt(numero)
    return raiz

print("Programa para calcular a raiz quadrada de um número")
print()

try:
    numero = float(input("Informe o número: "))
    print()
    raiz = calcula_raiz_quadrada(numero)
    print(f"A raiz quadrada de {numero} é {raiz:.2f}")
except:
    print("Valor inválido")