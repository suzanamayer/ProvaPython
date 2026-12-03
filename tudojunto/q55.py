# 55. Uma operadora de celular possui 2 planos: o plano básico e o plano completo.
# a. O plano básico custa R$60,00, com 20GB de internet, ligações ilimitadas e 200
# SMS. Neste plano, o cliente pode adicionar o envio de SMS ilimitado, o que fará o
# plano custar R$70,00.
# b. O plano completo custa R$95,00, com 50GB de internet, ligações ilimitadas e SMS
# ilimitados. Neste plano, o cliente pode optar por adicionar o roaming internacional
# em todos os países, o que fará o plano custar R$125,00.
# Faça um algoritmo que ajude o vendedor a montar o plano para o cliente. O
# algoritmo deve solicitar as opções e, depois, apresentar o valor mensal do plano de
# acordo com as opções escolhidas.

print("Programa para montar o plano de celular do cliente")
print()

# Entrada de dados
print()

print("Planos disponíveis")
print("1 = Básico: R$ 60,00 (20GB, ligações ilimitadas e 200 SMS)")
print("    Com SMS ilimitado: R$ 70,00")
print("2 = Completo: R$ 95,00 (50GB, ligações e SMS ilimitados)")
print("    Com roaming internacional: R$ 125,00")

print()

plano = int(input("Escolha o plano (1 = básico, 2 = completo): "))

print()

adicional = 0
if plano == 1:
    adicional = int(input("Deseja adicionar SMS ilimitado? (1 = sim, 2 = não): "))
elif plano == 2:
    adicional = int(input("Deseja adicionar roaming internacional? (1 = sim, 2 = não): "))

print()

# Processamento
valor_mensal = 0
if plano == 1:
    if adicional == 1:
        valor_mensal = 70
    elif adicional == 2:
        valor_mensal = 60
elif plano == 2:
    if adicional == 1:
        valor_mensal = 125
    elif adicional == 2:
        valor_mensal = 95

# Saída de dados
if valor_mensal == 0:
    print("Opção inválida")
else:
    print(f"Valor mensal do plano = R$ {valor_mensal:.2f}")

print()