# Apresentação
print("Programa para calcular a conta de internet")
print()

# Valores
mens_fixa = 55.00
franq_gb = 100
precoamais = 5.00

# Entrada de dados
consumo_cliente = float(input("Digite a quantidade de dados consumida: "))
print()

# Inicializa o valor excedente como zero
valor_excedente = 0.0

# Processamento
if consumo_cliente > franq_gb:
    gb_excedentes = consumo_cliente - franq_gb
    valor_excedente = gb_excedentes * precoamais

total_a_pagar = mens_fixa + valor_excedente

# Saída de dados
if valor_excedente > 0:
    print(f"Consumo excedente: {consumo_cliente - franq_gb:.1f} GB")
    print()
    print(f"Taxa de excedente: R$ {valor_excedente:.2f}")
    print()
else:
    print("Consumo dentro da franquia contratada.")
    print()
print(f"Valor total a pagar: R$ {total_a_pagar:.2f}")
print()
