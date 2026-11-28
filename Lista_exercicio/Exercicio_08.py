
# 8) Uma loja oferece descontos de acordo com o valor total da compra.
# Solicite o nome do cliente e o valor da compra.
# Abaixo de R$ 100: 0%
# De R$ 100 até menos de R$ 500: 5%
# De R$ 500 até menos de R$ 1.000: 10%
# R$ 1.000 ou mais: 15%

# --- Descontos de acordo com o valor da compra.

nome_cliente = str(input('Digite o seu nome: '))
valor_compra = float(input('Digite o valor da compra: '))

desconto_baixo = 0.05
desconto_medio = 0.10
desconto_alto = 0.15

if valor_compra >= 100 and valor_compra < 500:
    desconto = desconto_baixo
elif valor_compra >= 500 and valor_compra < 1000:
    desconto = desconto_medio
elif valor_compra >= 1000:
    desconto = desconto_alto
else:
    desconto = 0

valor_total = valor_compra * (1 - desconto)

print(f'Valor total a pagar: R$ {valor_total:.2f}')