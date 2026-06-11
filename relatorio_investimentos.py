import pandas as pd
import numpy as np
import logging

# =========================
# LOGGING
# =========================

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger()

# =========================
# LISTA DE ATIVOS (SIMULANDO BOLSA)
# =========================

ativos_disponiveis = [
    'PETR4', 'VALE3', 'ITUB4', 'BBDC4', 'ABEV3',
    'WEGE3', 'MGLU3', 'BBAS3', 'RENT3', 'LREN3'
]

# =========================
# GERAR DADOS SIMULADOS
# =========================

def gerar_dados(ativos):
    logger.info("Gerando dados simulados...")

    datas = pd.date_range(start="2023-01-01", periods=5)

    dados = []

    for ativo in ativos:
        preco_base = np.random.uniform(10, 100)

        for data in datas:
            preco = preco_base + np.random.uniform(-5, 5)
            quantidade = np.random.randint(10, 100)

            dados.append([ativo, data, preco, quantidade])

    df = pd.DataFrame(dados, columns=['Ativo', 'Data', 'Preco', 'Quantidade'])

    return df

# =========================
# TRATAMENTO
# =========================

def tratar_dados(df):
    df['Data'] = pd.to_datetime(df['Data'], errors='coerce')
    df = df.dropna()

    df['Preco'] = df['Preco'].abs()
    df['Quantidade'] = df['Quantidade'].astype(int)

    return df

# =========================
# MÉTRICAS
# =========================

def calcular_metricas(df):
    df['Valor_Total'] = df['Preco'] * df['Quantidade']
    df['Retorno'] = df.groupby('Ativo')['Preco'].pct_change()
    return df

# =========================
# INSIGHTS
# =========================

def gerar_insights(df):
    insights = []

    for ativo in df['Ativo'].unique():
        media_retorno = df[df['Ativo'] == ativo]['Retorno'].mean()

        if media_retorno > 0:
            insights.append(f"{ativo}: tendência de alta 📈")
        else:
            insights.append(f"{ativo}: possível queda 📉")

    return insights

# =========================
# RELATÓRIO
# =========================

def gerar_relatorio(df, insights):
    print("\n--- RESUMO DO PORTFÓLIO ---")
    print(df.groupby('Ativo')['Valor_Total'].sum().sort_values(ascending=False))

    print("\n--- INSIGHTS ---")
    for i in insights:
        print("-", i)

# =========================
# MENU DE SELEÇÃO
# =========================

def selecionar_ativos():
    print("\nAtivos disponíveis:")
    for i, ativo in enumerate(ativos_disponiveis):
        print(f"{i} - {ativo}")

    escolha = input("Digite os números dos ativos (ex: 0,1,2): ")
    indices = [int(i.strip()) for i in escolha.split(",")]

    selecionados = [ativos_disponiveis[i] for i in indices]

    return selecionados

# =========================
# EXECUÇÃO
# =========================

if __name__ == "__main__":
    logger.info("Iniciando automação...")

    ativos = selecionar_ativos()
    df = gerar_dados(ativos)

    df = tratar_dados(df)
    df = calcular_metricas(df)

    insights = gerar_insights(df)
    gerar_relatorio(df, insights)

    logger.info("Processo finalizado.")