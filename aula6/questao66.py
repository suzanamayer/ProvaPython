# Entrada de dados
print()
numero = int(input("Informe um número inteiro: "))
print()

# Processamento
if numero < 0:
    fatorial = None
else:
    fatorial = 1
    i = numero
    while i >= 1:
        fatorial = fatorial * i
        i = i - 1

# Saída de dados
if numero < 0:
    print("Números negativos não possuem fatorial.")
else:
    print(f"O fatorial de {numero} é {fatorial}")
print()