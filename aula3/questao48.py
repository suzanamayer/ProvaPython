# Apresentação
print()
print("Programa que que solicite a sigla de um estado brasileiro")
print("e que devolva para o usuário a que região")
print()

# Entrada de dados
estado = str(input("Digite a sigla do estado:"))

# Saída de dados
if (estado == "RS") or (estado == "SC") or (estado == "PR"):
    print("Região Sul")

elif (estado == "SP") or (estado == "RJ") or (estado == "MG") or (estado == "ES"):
    print("Região Sudeste")

elif (estado == "GO") or (estado == "MT") or (estado == "MS") or (estado == "DF"):
    print("Região Centro-Oeste")

elif (estado == "BA") or (estado == "SE") or (estado == "AL") or (estado == "PE") or (estado == "PB") or (estado == "RN") or (estado == "CE") or (estado == "PI") or (estado == "MA"):
    print("Região Nordeste")

elif (estado == "AM") or (estado == "RR") or (estado == "AP") or (estado == "PA") or (estado == "TO") or (estado == "RO") or (estado == "AC"):
    print("Região Norte")

else:
    print("Sigla inválida!")