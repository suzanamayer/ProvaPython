# Entrada de dados
print()
x = float(input("Informe o valor de x: "))
print()
s = 0
i = 1
# Processamento
while i <= 30:
    s = s + x / i  
    i = i + 1      
# Saída de dados
print(f"A soma dos 30 termos é: {s}")
print()