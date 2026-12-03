# Apresentação
print()
print("Programa para identificar em qual categoria")
print("um atleta se encaixa de acordo com a idade")
print()

# Entrada de dados
idade = float(input("Informe a idade do atleta: "))
print()

# Processamento e saída de dados
if idade <= 5:
    print("A categoria do atleta é pré-mirim")
if idade >= 6 and idade <= 7:
    print("A categoria do atleta é mirim")
if idade >= 8 and idade <= 11:
    print("A categoria do atleta é infantil")
if idade >= 12 and idade <= 15:
    print("A categoria do atleta é infanto")
if idade >= 16 and idade <= 17:
    print("A categoria do atleta é juvenil")
if idade >= 18:
    print("A categoria do atleta é adulto")
print()