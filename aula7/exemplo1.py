import math

print("Programa para converter a leitura de 3 sensores")
print("para as temperaturas em °C")
print()

r1 = float(input("Informe a resistência medida pelo sensor 1: "))
r2 = float(input("Informe a resistência medida pelo sensor 2: "))
r3 = float(input("Informe a resistência medida pelo sensor 3: "))

temperatura1 = 1 / (298.15 ** -1 + 3950 ** -1 * math.log10(r1 / 10000)) - 273.15
temperatura2 = 1 / (298.15 ** -1 + 3950 ** -1 * math.log10(r2 / 10000)) - 273.15
temperatura3 = 1 / (298.15 ** -1 + 3950 ** -1 * math.log10(r3 / 10000)) - 273.15

print()
print(f"O sensor 1 mediu {temperatura1:.2f}°C")
print(f"O sensor 2 mediu {temperatura2:.2f}°C")
print(f"O sensor 3 mediu {temperatura3:.2f}°C")