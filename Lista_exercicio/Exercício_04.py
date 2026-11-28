
# 4) Escreva um programa que pergunte o preço de três produtos e indique
# qual o produto com menor preço.

product_1 = float(input('Digite qual o valor do produto 1: '))
product_2 = float(input('Digite qual o valor do produto 2: '))
product_3 = float(input('Digite qual o valor do produto 3: '))

menor_preco = min(product_1, product_2, product_3)

if product_1 == menor_preco:
    print(f'O primeiro produto tem o menor preço de {product_1}.')
elif product_2 == menor_preco:
    print(f'O segundo produto tem o menor preço de {product_2}.')
else:
    print(f'O terceiro produto tem o menor preço')