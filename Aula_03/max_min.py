
vendas = [150, 280, 350, 120, 500]

total = sum(vendas)
quantidade = len(vendas)
media = total / quantidade
maior = max(vendas)
menor = min(vendas)

print(f'Total: R$ {total:.2f}')
print(f'Quantidade: R$ {quantidade:.2f}')
print(f'Média: R$ {media:.2f}')
print(f'Maior Venda: R$ {maior:.2f}')
print(f'Menor Venda: R$ {menor:.2f}')

