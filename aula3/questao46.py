# Apresentação
print()
print("Programa para calcular o percentual de acertos")
print("de um aluno em  uma avaliação")
print()

# Entrada de dados
questoes = float(input("Informe a quantidade de questões da prova: "))
print()
acertos = float(input("Informe a quantidade de acertos na prova: "))
print()

# Processamento
percentual = (acertos / questoes) * 100
print()

# Saída de dados
print(f"Sua nota na avaliação foi {percentual:.2f}")
print()
if percentual >= 80:
    print("Parabéns!")
elif percentual >= 70:
    print("Você foi bem, mas estude mais.")
elif percentual >= 50:
    print("Você precisa estudar mais!")
else:
    print("Você precisa estudar BEM mais!")