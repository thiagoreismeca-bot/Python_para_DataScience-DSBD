
# 9) Uma empresa deseja identificar o nível de consumo energético de suas máquinas.
# Solicite o nome da máquina, sua potência em kW e a quantidade de horas de funcionamento.

# --- Qual o nível de consumo energético de suas máquinas

nome_maquina = str(input('Digite o nome da máquina: '))
potencia_kw = float(input('Digite o valor da potência: '))
horas_funcio = float(input('Digite a qtd de horas de funcionamento: '))

consumo = potencia_kw * horas_funcio

if consumo < 100:
    print('Baixo Consumo')
elif consumo >= 100 and consumo < 300:
    print('Consumo Moderado')
else:
    print('Alto Consumo')
    