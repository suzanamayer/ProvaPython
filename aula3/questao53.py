# Apresentação
print()
print("Programa para calcular o peso cúbico de um pacote")
print("e informar qual peso será considerado no cálculo do frete")
print()

# Entrada de dados
formato = input("Informe o formato do pacote (retangular/cilindrico): ")
print()

peso_fisico = float(input("Informe o peso físico do pacote (em kg): "))
print()

if formato == "retangular":
    altura = float(input("Informe a altura (em cm): "))
    largura = float(input("Informe a largura (em cm): "))
    comprimento = float(input("Informe o comprimento (em cm): "))
    print()
    peso_cubico = (altura * largura * comprimento) / 6000
else:
    raio = float(input("Informe o raio (em cm): "))
    comprimento = float(input("Informe o comprimento (em cm): "))
    print()
    peso_cubico = (4 * raio ** 2 * comprimento) / 6000

# Saída de dados
print(f"O peso físico é: {peso_fisico:.2f} kg")
print(f"O peso cúbico é: {peso_cubico:.2f} kg")
print()

if peso_fisico >= peso_cubico:
    print("Os custos serão calculados considerando o peso físico")
else:
    print("Os custos serão calculados considerando o peso cúbico")

print()