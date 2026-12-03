# 36. Faça um algoritmo que solicite 2 números inteiros. Caso a diferença entre eles
# seja 10 ou menos, mostre a mensagem "Os valores muito próximos"; caso contrário,
# mostre a mensagem "Ok".
# Dica: busque informações e exemplos de como utilizar a função chamada "abs". Ela
# pode ser útil nesta questão.

print("Programa para verificar a diferença entre dois números")
print()

# Entrada de dados
print()

numero1 = int(input("Informe o primeiro número: "))

print()

numero2 = int(input("Informe o segundo número: "))

print()

# Processamento
diferenca = abs(numero1 - numero2)

# Saída de dados
if diferenca <= 10:
    print("Os valores muito próximos")
else:
    print("Ok")

print()