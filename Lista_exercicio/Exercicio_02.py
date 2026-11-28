
# 2) Escreva um programa que solicite o percentual de crescimento de produção de uma empresa e informe se houve um crescimento
# (porcentagem positiva) ou um decrescimento (porcentagem negativa)


Crescimento = float(input('Digite o % de crscimento da produção:'))   # Usando float para números decimais

if Crescimento > 0:
    print(f'Houve um crescimento de {Crescimento}%')

else:
    print(f'Houve um decrescimento de {Crescimento}%')
    