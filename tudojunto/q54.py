# 54. Faça um algoritmo que apresente ao usuário os valores dos planos de internet
# fornecidos por um provedor. Inicialmente, peça para o usuário escolher entre o
# plano de internet de 300 Mbps ou 600 Mbps.
# a. Para o plano de 300 Mbps, pergunte se o cliente deseja alugar um roteador ou se
# irá utilizar um roteador próprio. Com roteador próprio, o valor será R$ 95,00; com
# roteador alugado, o valor será R$ 105,00.
# b. Para o plano de 600 Mbps, pergunte se o cliente deseja contratar fidelidade. Com
# fidelidade o valor será R$ 120,00; sem fidelidade, R$ 150,00.
# Faça um algoritmo que ajude a equipe desse provedor a calcular o valor mensal dos
# planos para um cliente. O algoritmo deve solicitar as opções e, com base nelas,
# apresentar o valor mensal do plano.

print("Programa para calcular o valor mensal do plano de internet")
print()

# Entrada de dados
print()

print("Planos disponíveis")
print("300 Mbps: R$ 95,00 (roteador próprio) ou R$ 105,00 (roteador alugado)")
print("600 Mbps: R$ 120,00 (com fidelidade) ou R$ 150,00 (sem fidelidade)")

print()

plano = int(input("Escolha o plano (300 ou 600): "))

print()

opcao = 0
if plano == 300:
    opcao = int(input("Roteador (1 = próprio, 2 = alugado): "))
elif plano == 600:
    opcao = int(input("Fidelidade (1 = com fidelidade, 2 = sem fidelidade): "))

print()

# Processamento
valor_mensal = 0
if plano == 300:
    if opcao == 1:
        valor_mensal = 95
    elif opcao == 2:
        valor_mensal = 105
elif plano == 600:
    if opcao == 1:
        valor_mensal = 120
    elif opcao == 2:
        valor_mensal = 150

# Saída de dados
if valor_mensal == 0:
    print("Opção inválida")
else:
    print(f"Valor mensal do plano = R$ {valor_mensal:.2f}")

print()