# Apresentação
print()
print("Programa que informa a qual geração uma pessoa pertence")
print()

# Entrada de dados
ano = int(input("Informe o seu ano de nascimento: "))
print()

# Saída de dados
if ano >= 1940 and ano <= 1959:
    print("Geração Baby Boomer")
elif ano >= 1960 and ano <= 1979:
    print("Geração X")
elif ano >= 1980 and ano <= 1994:
    print("Geração Y")
elif ano >= 1995 and ano <= 2009:
    print("Geração Z")
elif ano >= 2010 and ano <= 2024:
    print("Geração Alpha")
else:
    print("Geração Beta")
print()