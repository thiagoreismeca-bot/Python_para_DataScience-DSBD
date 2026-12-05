
# Exemplo com pandas e Biblioteca plotly

import pandas as pd
import plotly.express as px

# Importar a Base de Dados

df = pd.read_csv('base_dados/vendas_industriais_500.csv')   
print(df.head())


# Definição das cores

cores_produtos ={
    "CLP": "#2563EB",
    "Inversor de frequência": "#14B8A6",
    "Motor elétrico": "#F59E0B",
    "Produto A": "#8B5CF6",
    "Sensor indutivo": "#EF4444"
}

# Criando o Gráfico Vertical

dados = df.groupby('produto', as_index = False) ['faturamento_rs'].sum()

fig = px.bar(
    dados,
    x = 'produto',
    y = 'faturamento_rs',
    color = 'produto',
    title = 'Faturamento total por produto',
    text_auto = True
)

fig.show()

# Criando Gráfico de Barras Horizontal

dados_1 = df.groupby('produto', as_index = False) ['unidades_vendidas'].sum()

fig_1 = px.bar(
    dados_1,
    x = 'unidades_vendidas',
    y = 'produto',
    color = 'produto',
    orientation = 'h',
    title = 'Quantidade vendida por produto',
    text_auto = True
)

fig_1.show()

# Criando Gráfico de Setores -  px.pie

dados_2 = df.groupby('produto', as_index = False) ['faturamento_rs'].sum()

fig_2 = px.pie(
    dados_2,
    names = 'produto',
    values = 'faturamento_rs',
    title = 'Participação no faturamento'
)

fig_2.show()


# Criando Gráfico de Rosca - Donut Chart

dados_3 = df.groupby('produto', as_index = False) ['unidades_vendidas'].sum()

fig_3 = px.pie(
    dados_3,
    names = 'produto',
    values = 'unidades_vendidas',
    hole = 0.5,
    title = 'Distribuição das unidades vendidas'
)

fig_3.show()