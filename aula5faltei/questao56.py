#Algoritmo tilizando o laço “while” para enviar a tabuada. O usuário deverá informar de qual número ele deseja ver a tabuada.

print("Programa para mostrar a tabuada.")
print()

tabuada = int(input("Qual tabuada você quer saber? "))

i = 0 #Define que a variavel começa em zero

while i <= 10:
    resultado = tabuada * i
    print(f"A tabuada é {i}x{tabuada} = {resultado:}")
    print()
    i = i + 1