# Apresentação
print("Programa que verifica a diferença entre dois números inteiros")
print()

# Entrada de dados
num1 = int(input("Informe o primeiro número inteiro: "))
num2 = int(input("Informe o segundo número inteiro: "))
print()

# Processamento e saída de dados
if abs(num1 - num2) <= 10:
    print("Os valores são muito próximos")
else:
    print("Ok")
print()