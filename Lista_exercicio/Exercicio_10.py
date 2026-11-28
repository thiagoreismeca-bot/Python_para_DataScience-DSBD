
# 10) Uma empresa deseja analisar o desempenho mensal de seus vendedores. Desenvolva um
# programa que solicite o nome de um vendedor, sua meta mensal e o valor total vendido.

nome_vendedor = str(input('Digite o nome do vendedor: '))
meta_mensal = float(input('Digite o valor da meta mensal: '))
total_vendido = float(input('Digite o valor total vendido: '))

percentual_ating = (total_vendido / meta_mensal) * 100

if percentual_ating < 80:
    print('Abaixo da meta')
elif percentual_ating >= 80 and percentual_ating < 100:
    print('Próximo da meta')
elif percentual_ating >= 100 and percentual_ating < 120:
    print('Meta atingida')
else:
    print('Meta superada')