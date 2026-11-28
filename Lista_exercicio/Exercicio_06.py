
# 6)
# Entendendo os dados:
# - Dados de vendas anuais
# - qtd de vendas: 2022 e 2023
# - cálculo de variação percentual

# Print terminal.1: Para variação acima de 20%: bonificação para o time de vendas.
# Print terminal.2: Para variação entre 2% e 20%: pequena bonificação para time de vendas.
# Print terminal.3: Para variação entre 2% e -10%: planejamento de políticas de incentivo às vendas.
# Print terminal.4: Para bonificações abaixo de -10%: corte de gastos.

# Criando as Variáveis:
vendas_2022 = float(input('Digite o valor total de vendas em 2022: '))
vendas_2023 = float(input('Digite o valor total de vendas em 2023: '))
variacao_percentual = ((vendas_2023 - vendas_2022) / vendas_2022) * 100

if variacao_percentual > 20:
    print('Bonificação para o time de vendas.')
elif variacao_percentual >= 2 and variacao_percentual <= 20:
    print('Pequena bonificação para time de vendas.')
elif variacao_percentual >= -10 and variacao_percentual <= 2:
    print('planejamento de políticas de incentivo às vendas.')
elif variacao_percentual < -10:
    print('Corte de gastos')
else:
    print('Variação fora de espec.')