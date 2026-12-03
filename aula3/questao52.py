# Apresentação
print()
print("Programa que solicita dois números e uma operação")
print("e efetua a operação sobre os dois termos informados")
print()

# Entrada de dados
num1 = float(input("Informe o primeiro número: "))
num2 = float(input("Informe o segundo número: "))
operacao = input("Informe a operação (+, -, *, /, **, \\/): ")
print()

# Processamento e saída de dados
if operacao == "+":
    resultado = num1 + num2
    print(f"O resultado é: {resultado}")
elif operacao == "-":
    resultado = num1 - num2
    print(f"O resultado é: {resultado}")
elif operacao == "*":
    resultado = num1 * num2
    print(f"O resultado é: {resultado}")
elif operacao == "/":
    resultado = num1 / num2
    print(f"O resultado é: {resultado}")
elif operacao == "**":
    resultado = num1 ** num2
    print(f"O resultado é: {resultado}")
elif operacao == "\\/":
    resultado = num1 ** (1 / num2)
    print(f"O resultado é: {resultado}")
else:
    print("Operação inválida")

print()