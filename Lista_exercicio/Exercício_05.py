
# 5) Escreva um programa que leia a quantidade de litros vendidos e o tipo de combustível
# (E para etanol, D para diesel, G - Gasolina) e calcule o valor a ser pago pelo cliente.

# etanol >=15L 4% por litro de desconto, se não é de 3% por litro
# diesel >=15L 5% por litro de desconto, se não é de 3% por litro
# gasolina >=20L 3% por litro de desconto, se não sem desconto

def calcular_valor_pago():
    litros = float(input('Digite a qtd de litros: '))
    tipo_combustivel = input('Digite o tipo de combustivel (E para Etanol, D para Diesel, G para Gasolina)')

    precos = {
        'E': 1.70,
        'D': 2.00,
        'G': 4.50
    }

    descontos = {
        'E': {'alto': 0.04, 'baixo': 0.03},
        'D': {'alto': 0.05, 'baixo': 0.03},
        'G': {'alto': 0.03, 'baixo': 0.00}
    }

    if tipo_combustivel not in precos:
        print('Inválido. Use E, D ou G.')
        return

    preco_unitario = precos[tipo_combustivel]

    if tipo_combustivel == 'E' and litros >= 15:
        desconto = descontos[tipo_combustivel]['alto']
    elif tipo_combustivel == 'D' and litros >= 15:
        desconto = descontos[tipo_combustivel]['alto']
    elif tipo_combustivel == 'G' and litros >= 20:
        desconto = descontos[tipo_combustivel]['alto']
    else:
        desconto = descontos[tipo_combustivel]['baixo']

    valor_total = litros * preco_unitario * (1 - desconto)

    print(f'Valor total a pagar: R$ {valor_total:.2f}')

    calcular_valor_pago()