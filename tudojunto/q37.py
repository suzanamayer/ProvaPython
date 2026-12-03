# 37. Faça um algoritmo que solicite a temperatura em graus Celsius. Se a temperatura
# for de 27°C ou superior, informe a mensagem "Temperatura elevada". Para outras
# temperaturas, mostre a mensagem "Temperatura ok".

print("Programa para verificar a temperatura")
print()

# Entrada de dados
print()

temperatura = float(input("Informe a temperatura em °C: "))

print()

# Processamento
# Saída de dados
if temperatura >= 27:
    print("Temperatura elevada")
else:
    print("Temperatura ok")

print()