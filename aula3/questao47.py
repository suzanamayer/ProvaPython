# Apresentação
print()
print("Programa para calcular o índice de massa corporal (IMC)")
print("e informar se o resultado está na faixa do normal ou não")
print()

# Entrada de dados
peso = float(input("Informe o seu peso em quilogramas: "))
print()
altura = float(input("Informe a sua altura em metros: "))
print()

# Processamento
IMC = peso / altura **2

# Saída de dados
print(f"O seu índice de massa corporal é de {IMC:.2f}")
print()
if IMC < 18.4:
    print("O seu índice de massa corporal está abaixo do normal")
elif IMC > 18.5 and IMC < 25:
    print("O seu índice de massa corporal está dentro do normal")
else:
    print("O seu índice de massa corpotal está acima do normal")
print()