# Apresentação
print()
print("Programa para auxiliar na identificação dos requisitos")
print("do serviço militar obrigatório para o usuário")
print()

# Entrada de dados
sexo = input("Informe o sexo (M/F): ")
print()

if sexo == "F":
    print("Mulheres não precisam fazer o alistamento militar obrigatório")
else:
    idade = int(input("Informe a idade: "))
    print()

    if idade == 18:
        print("Você deve fazer o alistamento militar neste ano")
    elif idade > 18:
        x = idade - 18
        print(f"Você deve ter feito o alistamento militar há {x} anos")
    else:
        x = 18 - idade
        print(f"Você deverá fazer o alistamento militar daqui a {x} anos")

print()