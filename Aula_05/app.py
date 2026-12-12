
# =====================================================================
# PROJETO FINAL - PYTHON PARA DATA SCIENCE (UNISENAI)
# Dashboard de máquinas industriais com Streamlit + Plotly + K-Means
#
# Como executar (no terminal, com o .venv ativo):
#     streamlit run app.py
# Depois, carregue o arquivo maquinas_industriais_100.csv na barra lateral.
# =====================================================================

# ---------------------------------------------------------------------
# 1. IMPORTAR BIBLIOTECAS
# ---------------------------------------------------------------------
import streamlit as st              # cria a página web (dashboard)
import pandas as pd                 # manipulação de tabelas (DataFrame)
import plotly.express as px         # gráficos interativos

from sklearn.cluster import KMeans                  # algoritmo de agrupamento
from sklearn.preprocessing import StandardScaler    # padronização dos dados

# ---------------------------------------------------------------------
# 2. CONFIGURAÇÃO DA PÁGINA
# Tem que ser o PRIMEIRO comando do Streamlit no código.
# ---------------------------------------------------------------------
st.set_page_config(
    page_title="S&M Business Analytics",
    page_icon="📊",
    layout="wide",       # usa a largura toda da tela
)

# ---------------------------------------------------------------------
# 3. PERSONALIZAÇÃO VISUAL (CSS)
# Muda a cor do título e deixa os cartões dos KPIs com fundo escuro.
# ---------------------------------------------------------------------
st.markdown("""
<style>
    /* Título principal */
    h1 { color: #00BFFF !important; }

    /* Fundo dos indicadores */
    [data-testid="stMetric"] {
        background-color: #1E293B;
        padding: 20px;
        border-radius: 12px;
    }

    /* Valores dos indicadores */
    [data-testid="stMetricValue"] {
        color: #38BDF8 !important;
        font-size: 32px;
        font-weight: bold;
    }

    /* Títulos dos indicadores */
    [data-testid="stMetricLabel"] { color: #FFFFFF !important; }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------
# 4. PALETAS DE CORES
# ---------------------------------------------------------------------
# Sequência de cores usada nos gráficos com várias categorias (turnos, clusters)
cores = ["#0068C9", "#FF4B4B", "#29B09D", "#FACA2B", "#803DF5", "#FF8700"]

# Dicionário que fixa uma cor para cada status.
# IMPORTANTE: as chaves precisam ser IGUAIS aos textos da coluna "status" do CSV.
cores_status = {
    "Não defeituosa": "#55C878",   # verde
    "Defeituosa": "#E65B55",       # vermelho
}

# ---------------------------------------------------------------------
# 5. BARRA LATERAL - INFORMAÇÕES DO CURSO
# ---------------------------------------------------------------------
st.sidebar.title("UNISENAI")
st.sidebar.subheader("Pós-graduação")
st.sidebar.write("Data Science e Big Data na Indústria")
st.sidebar.divider()

st.sidebar.subheader("Disciplina")
st.sidebar.write("Python para Data Science")
st.sidebar.write("Professor: Daniel Vieira")
st.sidebar.write("Data: 12/12/2026")
st.sidebar.divider()

st.sidebar.subheader("Tecnologias utilizadas")
st.sidebar.markdown("""
- Python
- Pandas
- Plotly
- Streamlit
- Scikit-learn
""")

# ---------------------------------------------------------------------
# 6. ÁREA PRINCIPAL - TÍTULO
# ---------------------------------------------------------------------
st.title("S&M Business Analytics")
st.subheader("Dashboard de análise - Máquinas Industriais")
st.markdown("""
Esta aplicação analisa uma base de máquinas industriais, apresenta indicadores
de desempenho e agrupa as máquinas com o algoritmo K-Means para apoiar a
equipe de manutenção.
""")

# ---------------------------------------------------------------------
# 7. CARREGAMENTO DO ARQUIVO
# ---------------------------------------------------------------------
st.sidebar.divider()
st.sidebar.subheader("Configurações da análise")

# Botão de upload. Enquanto ninguém escolhe um arquivo, "arquivo" vale None.
arquivo = st.sidebar.file_uploader(
    "Selecione a base de máquinas",
    type=["csv", "json"],
)

# Se ainda não tem arquivo: mostra um aviso e PARA o código aqui.
# Isso evita ter que colocar todo o resto do código dentro de um "if".
if arquivo is None:
    st.info("Selecione a base de máquinas (CSV ou JSON) na barra lateral para iniciar a análise.")
    st.stop()

# ---------------------------------------------------------------------
# 8. LEITURA DO ARQUIVO
# try/except: se der erro na leitura, mostra mensagem amigável em vez de quebrar.
# ---------------------------------------------------------------------
try:
    if arquivo.name.lower().endswith(".csv"):
        df = pd.read_csv(arquivo)
    else:
        df = pd.read_json(arquivo)
except Exception as erro:
    st.error(f"Erro ao carregar o arquivo: {erro}")
    st.stop()

# ---------------------------------------------------------------------
# 9. VALIDAÇÃO DA BASE
# ---------------------------------------------------------------------
colunas_necessarias = [
    "maquina",
    "turno",
    "producao_unidades",
    "vibracao_mm_s",
    "corrente_a",
    "temperatura_c",
    "status",
]

# Confere se TODAS as colunas da lista existem na base
if not set(colunas_necessarias).issubset(df.columns):
    st.error("A base não possui as colunas necessárias.")
    st.write("Colunas esperadas:", colunas_necessarias)
    st.stop()

if df.empty:
    st.error("A base de dados está vazia.")
    st.stop()

# Garante que as colunas numéricas sejam números.
# errors="coerce": o que não for número vira vazio (NaN) e é pego na checagem abaixo.
colunas_numericas = ["producao_unidades", "vibracao_mm_s", "corrente_a", "temperatura_c"]
for coluna in colunas_numericas:
    df[coluna] = pd.to_numeric(df[coluna], errors="coerce")

# Remove espaços extras do texto do status (ex.: "Defeituosa " vira "Defeituosa")
df["status"] = df["status"].astype(str).str.strip()

# Verifica se sobrou algum valor vazio ou inválido
if df[colunas_necessarias].isnull().any().any():
    st.error("A base possui valores ausentes ou inválidos.")
    st.stop()

# Guarda uma cópia da base original (antes de criarmos a coluna "cluster")
df_original = df.copy()

# ---------------------------------------------------------------------
# 10. INFORMAÇÕES DO ARQUIVO NA BARRA LATERAL
# ---------------------------------------------------------------------
st.sidebar.success("Base carregada com sucesso!")
st.sidebar.write(f"Arquivo: {arquivo.name}")
st.sidebar.write(f"Registros: {len(df)}")
st.sidebar.write(f"Colunas: {len(df.columns)}")
st.sidebar.divider()

# Slider para escolher o número de clusters. O enunciado pede de 2 a 6.
k = st.sidebar.slider(
    "Número de clusters (K)",
    min_value=2,
    max_value=6,
    value=3,
)

# ---------------------------------------------------------------------
# 11. VISUALIZAR OS REGISTROS DA BASE
# O expander é uma caixa que abre e fecha, para a tabela não ocupar a tela toda.
# ---------------------------------------------------------------------
with st.expander("Visualizar base de dados"):
    st.dataframe(df_original)

# ---------------------------------------------------------------------
# 12. INDICADORES DE DESEMPENHO (KPIs)
# ---------------------------------------------------------------------
st.divider()
st.subheader("Indicadores de desempenho")

qtd_maquinas = len(df)                                         # 1 linha = 1 máquina
qtd_defeituosas = len(df[df["status"] == "Defeituosa"])        # filtra e conta
pct_defeituosas = qtd_defeituosas / qtd_maquinas * 100         # percentual

temp_media = df["temperatura_c"].mean()        # .mean() = média
corrente_media = df["corrente_a"].mean()
vibracao_media = df["vibracao_mm_s"].mean()

# Linha 1: indicadores de quantidade
col1, col2, col3 = st.columns(3)
col1.metric("Quantidade total de máquinas", qtd_maquinas)
col2.metric("Máquinas defeituosas", qtd_defeituosas)
col3.metric("% de máquinas defeituosas", f"{pct_defeituosas:.1f}%")   # :.1f = 1 casa decimal

# Linha 2: médias operacionais
col4, col5, col6 = st.columns(3)
col4.metric("Temperatura média", f"{temp_media:.2f} °C")
col5.metric("Corrente elétrica média", f"{corrente_media:.2f} A")
col6.metric("Vibração média", f"{vibracao_media:.2f} mm/s")

# ---------------------------------------------------------------------
# 13. GRÁFICOS DE ANÁLISE EXPLORATÓRIA
# ---------------------------------------------------------------------
st.divider()
st.subheader("Análise exploratória")

# --- Gráfico 1: Rosca (pizza) - distribuição das máquinas por status ---
# value_counts() conta quantas linhas tem cada status.
# reset_index() transforma o resultado numa tabela com duas colunas.
qtde_maquinas_st = df["status"].value_counts().reset_index()
qtde_maquinas_st.columns = ["status", "quantidade"]

fig_setor = px.pie(
    qtde_maquinas_st,
    names="status",
    values="quantidade",
    color="status",
    color_discrete_map=cores_status,
    hole=0.6,                      # hole transforma a pizza em rosca
    title="Distribuição das máquinas por status",
)
fig_setor.update_traces(textinfo="label+percent")   # mostra nome e % em cada fatia
# Texto no centro da rosca com o total de máquinas
fig_setor.add_annotation(text=f"<b>{qtd_maquinas}</b><br>máquinas",
                         x=0.5, y=0.5, showarrow=False, font_size=20)

# --- Gráfico 2: Barras - produção total por turno ---
# groupby = "tabela dinâmica": separa por turno e soma a produção de cada um
producao_turno = df.groupby("turno", as_index=False)["producao_unidades"].sum()

fig_turno = px.bar(
    producao_turno,
    x="turno",
    y="producao_unidades",
    color="turno",
    text_auto=True,                # escreve o valor em cima da barra
    color_discrete_sequence=cores,
    title="Produção total por turno",
    labels={"producao_unidades": "Produção (unidades)", "turno": "Turno"},
)

g1, g2 = st.columns(2)
g1.plotly_chart(fig_setor)
g2.plotly_chart(fig_turno)

# --- Gráfico 3: Barras agrupadas - quantidade de máquinas por turno e status ---
# Agrupa por DUAS colunas e conta as linhas de cada combinação (.size())
turno_status = df.groupby(["turno", "status"]).size().reset_index(name="quantidade")

fig_turno_status = px.bar(
    turno_status,
    x="turno",
    y="quantidade",
    color="status",
    barmode="group",               # barras lado a lado (sem isso ficam empilhadas)
    text_auto=True,
    color_discrete_map=cores_status,
    title="Quantidade de máquinas por turno e status",
)

# --- Gráfico 4: Dispersão - vibração x temperatura por status ---
fig_disp_status = px.scatter(
    df,
    x="vibracao_mm_s",
    y="temperatura_c",
    color="status",
    color_discrete_map=cores_status,
    hover_data=["maquina", "turno"],     # aparece ao passar o mouse no ponto
    title="Vibração x temperatura por status",
    labels={"vibracao_mm_s": "Vibração (mm/s)", "temperatura_c": "Temperatura (°C)"},
)

g3, g4 = st.columns(2)
g3.plotly_chart(fig_turno_status)
g4.plotly_chart(fig_disp_status)

# ---------------------------------------------------------------------
# 14. MACHINE LEARNING - K-MEANS
# ---------------------------------------------------------------------
st.divider()
st.subheader("Agrupamento com K-Means")
st.caption("Variáveis usadas: produção, vibração, corrente e temperatura. "
           "A coluna status NÃO entra no treino; ela é usada só para analisar os grupos.")

# Variáveis pedidas no enunciado (sem o status!)
variaveis = ["producao_unidades", "vibracao_mm_s", "corrente_a", "temperatura_c"]
X = df[variaveis]

# Padronização: coloca todas as variáveis na mesma escala (média 0, desvio 1).
# Sem isso, a produção (centenas) "pesaria" muito mais que a vibração (unidades).
scaler = StandardScaler()
X_padronizado = scaler.fit_transform(X)

# --- Método do cotovelo ---
# Treina o K-Means com K de 1 a 10 e guarda a inércia de cada um.
# Inércia = quão longe os pontos estão do centro do seu grupo (menor = grupos mais "apertados").
# O "cotovelo" é onde a curva para de cair muito.
inercias = []
for i in range(1, 11):
    modelo_cotovelo = KMeans(n_clusters=i, random_state=42, n_init=10)
    modelo_cotovelo.fit(X_padronizado)
    inercias.append(modelo_cotovelo.inertia_)

df_cotovelo = pd.DataFrame({"clusters": range(1, 11), "inercia": inercias})

fig_cotovelo = px.line(
    df_cotovelo,
    x="clusters",
    y="inercia",
    markers=True,
    title="Método do cotovelo",
    labels={"clusters": "Número de clusters", "inercia": "Inércia"},
)
fig_cotovelo.add_vline(x=k, line_dash="dash", line_color="red",
                       annotation_text=f"K = {k}")   # marca o K escolhido no slider
fig_cotovelo.update_xaxes(dtick=1)                   # mostra todos os números no eixo X

# --- Treino do modelo com o K escolhido ---
# random_state=42: fixa o sorteio inicial, para o resultado não mudar a cada execução
# n_init=10: roda 10 vezes e fica com o melhor resultado
modelo = KMeans(n_clusters=k, random_state=42, n_init=10)

# fit_predict treina e devolve o número do grupo de cada máquina (0, 1, 2...)
df["cluster"] = modelo.fit_predict(X_padronizado)

# Converte para texto: assim o Plotly trata o cluster como CATEGORIA (cores separadas)
df["cluster"] = df["cluster"].astype(str)

# --- Gráfico 5: Dispersão - vibração x temperatura por cluster ---
fig_disp_cluster = px.scatter(
    df.sort_values("cluster"),           # ordena para a legenda ficar 0, 1, 2...
    x="vibracao_mm_s",
    y="temperatura_c",
    color="cluster",
    color_discrete_sequence=cores,
    hover_data=["maquina", "status"],
    title=f"Vibração x temperatura por cluster (K = {k})",
    labels={"vibracao_mm_s": "Vibração (mm/s)", "temperatura_c": "Temperatura (°C)"},
)

k1, k2 = st.columns(2)
k1.plotly_chart(fig_cotovelo)
k2.plotly_chart(fig_disp_cluster)

# --- Gráfico 6: Barras agrupadas - defeituosas e não defeituosas por cluster ---
cluster_status = df.groupby(["cluster", "status"]).size().reset_index(name="quantidade")

fig_cluster_status = px.bar(
    cluster_status,
    x="cluster",
    y="quantidade",
    color="status",
    barmode="group",
    text_auto=True,
    color_discrete_map=cores_status,
    title="Máquinas defeituosas e não defeituosas por cluster",
)
st.plotly_chart(fig_cluster_status)

# --- Tabela: características operacionais médias de cada cluster ---
st.markdown("**Características operacionais médias por cluster**")

resumo = df.groupby("cluster")[variaveis].mean().round(2)       # média de cada variável
resumo["qtd_maquinas"] = df.groupby("cluster").size()           # quantas máquinas no grupo
resumo["qtd_defeituosas"] = (
    df[df["status"] == "Defeituosa"].groupby("cluster").size()
)
resumo["qtd_defeituosas"] = resumo["qtd_defeituosas"].fillna(0).astype(int)  # grupo sem defeito = 0
resumo["% defeituosas"] = (resumo["qtd_defeituosas"] / resumo["qtd_maquinas"] * 100).round(1)

st.dataframe(resumo)

# Destaque automático do cluster com maior % de defeituosas (ajuda na pergunta 1)
pior = resumo["% defeituosas"].idxmax()
st.info(f"Com K = {k}, o cluster **{pior}** tem a maior concentração de máquinas "
        f"defeituosas: {resumo.loc[pior, '% defeituosas']}%.")

# ---------------------------------------------------------------------
# 15. RESULTADOS E DOWNLOAD
# ---------------------------------------------------------------------
st.divider()
with st.expander("Visualizar resultados do agrupamento"):
    st.dataframe(df)

# Baixa a base com a coluna "cluster" incluída
st.download_button(
    label="Baixar resultados do agrupamento",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="maquinas_agrupadas.csv",
    mime="text/csv",
)

# ---------------------------------------------------------------------
# 16. RODAPÉ
# ---------------------------------------------------------------------
st.divider()
st.caption("Python para Data Science | UNISENAI | 2026")

