def fahrenheit_para_celcius(fahrenheit):
    t = 5 * (fahrenheit - 32) / 9
    return t


print("Programa para converter graus Fahrenheit para graus Celcius")
print()

t1 = float(input("Informe a 1a temperatura, em F: "))
print()
t2 = float(input("Informe a 2a temperatura, em F: "))
print()

celcius1 = fahrenheit_para_celcius(t1)
celcius2 = fahrenheit_para_celcius(t2)

print(f"1a temperatura = {celcius1:.2f}C")
print()
print(f"2a temperatura = {celcius2:.2f}C")
print()