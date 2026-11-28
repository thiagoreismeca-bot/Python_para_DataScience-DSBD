
soma = 0      # Inicializar variável para armazenar somas das temperaturas

for i in range(5):   # Loop de 0-4 para solicitar entradas de temperatura
    temperatura = float(input(f'Temperatura {i + 1}: ')) # Lista de temperatura 1,2,3,4,5
    soma += temperatura  # soma das temperaturas

media = soma / 5  # Calcular média

print(f'Temperatura média: {media:.2f} ºC')  # Exibição

