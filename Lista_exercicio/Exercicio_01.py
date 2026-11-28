# 1)Escreva um programa que peça à pessoa usuária para fornecer dois números e exibir o número maior.


Num1 = int(input('Digite o primeiro número:'))   # int: para números inteiros
Num2 = int(input('Digite o segundo número:'))    # input: para visualizar a mensagem escrita

if Num1 > Num2:                                  # if: Condições 'SE'
    print(f'O maior é {Num1}')                   # Print: Aparecer no cursor
                                                 # f',{Num1}: Lógica true retornar 'Num1', false 'Num2'
else:
    print(f'O maior é {Num2}')