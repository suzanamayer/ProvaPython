def fahrenheit_para_celsius(fahrenheit):
    ''' Calcula a temperatura em graus Celsius
    com base na temperatura em graus Fahrenheit. '''
    c = 5 * (fahrenheit - 32) / 9
    return c

print("Programa para converter duas temperaturas de Fahrenheit para Celsius")
print()

f1 = float(input("Informe a 1a temperatura, em F: "))
print()
f2 = float(input("Informe a 2a temperatura, em F: "))

celsius1 = fahrenheit_para_celsius(f1)
celsius2 = fahrenheit_para_celsius(f2)
print()

print(f"A 1a temperatura em Celsius é {celsius1:.2f}")
print(f"A 2a temperatura em Celsius é {celsius2:.2f}")