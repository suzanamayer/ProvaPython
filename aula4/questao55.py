# Apresentação
print()
print("Programa para apresentar os planos de uma operadora")
print()
print("A operadora de celular possui 2 planos: o básico e o completo")
print()
print("O plano básico custa R$60,00, com 20GB de internet, ligações")
print("ilimitadas e 200 SMS. Neste plano, o cliente pode adicionar o")
print("o envio de SMS ilimitado, o que fará o plano custar R$70,00.")
print()
print("O plano completo custa R$95,00, com 50GB de internet, ligações")
print("ilimitadas e SMS ilimitados. Neste plano, o cliente pode optar")
print("por adicionar o roaming internacional em todos os países, o que")
print("fará o plano custar R$125,00.")
print()

# Entradas e saídas
print("Informe se você deseja continuar com o plano básico ou o completo:")
print()
plano = input("(b/c): ")
print()
if plano == "b":
    adicionar = input("Você deseja adicionar o envio de SMS ilimitado? (s/n): ")
    if adicionar == "s":
        print("O plano custa R$ 70,00")
    if adicionar == "n":
        print("O plano custa R$ 60,00")
if plano == "c":
    roaming = input("Você deseja adicionar o roaming internacional? (s/n): ")
    if roaming == "s":
        print("O plano custa R$ 125,00")
    if roaming == "n":
        print("O plano custa R$ 95,00")
print()