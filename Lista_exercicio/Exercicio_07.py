
# 7) Desenvolva um programa que solicite dois números e uma operação
# matemática (+, -, * ou /). Utilize estruturas condicionais para identificar
# a operação e apresentar o resultado. Caso o usuário escolha uma
# divisão por zero, exiba uma mensagem de erro.

num1 = float(input('Digite o valor do primeiro número: '))
num2 = float(input('Digite o valor do segundo número: '))
operacao = input('Digite a operação (+, -, /, *): ')

if operacao == '+':
    resultado_soma = num1 + num2
    print(f'Resposta: {resultado_soma}')
elif operacao == '-':
    resultado_sub = num1 - num2
    print(f'Resposta: {resultado_sub}')
elif operacao == '*':
    resultado_mult = num1 * num2
    print(f'Resposta: {resultado_mult}')
elif operacao == '/':
    if num2 != 0:
        resultado_div = num1 / num2
        print(f'Resposta: {resultado_div}')
    else:
        print('Divisão por 0 não permitida.')
else:
    print('Operação inválida. Digite novamente')