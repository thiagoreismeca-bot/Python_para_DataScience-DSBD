
# 3) Escreva um programa que leia valores médios de preços de um modelo de carro por 3 anos consecutivos e exiba
# o valor mais alto e mais baixo entre esses três anos


Ano1 = int(input('Digite o preço médio do carro no primeiro ano:'))
Ano2 = int(input('Digite o preço médio do carro no segundo ano:'))
Ano3 = int(input('Digite o preço médio do carro no terceiro ano:'))

if Ano1 > Ano2 and Ano1 > Ano3:
    print(f'O preço mais alto foi de {Ano1:.2f}')

elif Ano2 > Ano1 and Ano2 > Ano3:
    print(f'O preço mais alto foi de {Ano2:.2f}')

else:
    print(f'O preço mais alto foi de {Ano3:.2f}')