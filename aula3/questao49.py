# Apresentação
print()
print("Programa para verificar se é possível formar um triângulo")
print("a partir de 3 valores informados")
print()

# Entrada de dados
x = float(input("Informe o valor de x: "))
y = float(input("Informe o valor de y: "))
z = float(input("Informe o valor de z: "))
print()

# Processamento e saída de dados
if x + y > z and x + z > y and y + z > x:
    print("É possível formar um triângulo com esses valores")
else:
    print("Não é possível formar um triângulo com esses valores")