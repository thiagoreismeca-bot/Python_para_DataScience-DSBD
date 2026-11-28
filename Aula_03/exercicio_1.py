#Exercício
# Ex 1) A empresa precisa armazenar os valores das vendas 
# realizadas durante o dia.
# Desenvolva um programa em Python que permita:

# Solicitar ao usuário o valor de cinco vendas.
# Armazenar os valores em uma lista.
# Exibir todas as vendas cadastradas.
# Exibir a quantidade de vendas realizadas.


vendas = []           # Armazenar os valores de vendas

for i in range(5):    # Solicitar o valor de 5 venda
    valor = float(input('Digite o valor da venda: '))
    vendas.append(valor)  # Adiciona o valor da venda à lista

total = sum(vendas)

print(vendas)
print(f'A qtd de vendas realizadas foi de {total}')