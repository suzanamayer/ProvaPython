# Apresentação
print()
print("Programa para apresentar os valores dos planos")
print("de internet fornecidos por um provedor")
print()

# Entrada de dados, processamento, e saídas
print("Planos de internet disponíveis: 300 Mbps e 600 Mbps: ")
print()
plano = input("Escolha o seu plano (300/600): ")
print()
if plano == "300":
    print("Você pode utilizar um roteador alugado ou próprio")
    roteador = input("Informe qual roteador você irá usar (a/p) ")
    print()
    if roteador == "p":
        print("O valor será de R$ 95,00")
    if roteador == "a":
        print("O valor será de R$ 105,00")
if plano == "600":
    print("Você pode escolher contratar fidelidade ou não")
    fidelidade = input("Informe se deseja contratar fidelidade (s/n): ")
    print()
    if fidelidade == "s":
        print("O valor será de R$ 120,00")
    if fidelidade == "n":
        print("O valor será de R$ 150,00")
print()