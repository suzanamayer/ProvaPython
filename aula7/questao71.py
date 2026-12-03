def identifica_categoria(idade):
    ''' Identifica a categoria de um atleta
    com base em sua idade. '''
    if idade <= 5:
        categoria = "pré-mirim"
    elif idade >= 6 and idade <= 7:
        categoria = "mirim"
    elif idade >= 8 and idade <= 11:
        categoria = "infantil"
    elif idade >= 12 and idade <= 15:
        categoria = "infanto"
    elif idade >= 16 and idade <= 17:
        categoria = "juvenil"
    else:
        categoria = "adulto"
    return categoria

print("Programa para identificar em qual categoria")
print("3 atletas se encaixam de acordo com a idade")
print()

idade1 = float(input("Informe a idade do 1o atleta: "))
print()
idade2 = float(input("Informe a idade do 2o atleta: "))
print()
idade3 = float(input("Informe a idade do 3o atleta: "))

categoria1 = identifica_categoria(idade1)
categoria2 = identifica_categoria(idade2)
categoria3 = identifica_categoria(idade3)
print()

print(f"A categoria do 1o atleta é {categoria1}")
print(f"A categoria do 2o atleta é {categoria2}")
print(f"A categoria do 3o atleta é {categoria3}")