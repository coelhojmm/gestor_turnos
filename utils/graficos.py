# utils/graficos.py

import matplotlib.pyplot as plt
import pandas as pd


def grafico_barras_turnos(tabela: pd.DataFrame, titulo: str = "Turnos por Colaborador"):
    """
    Gera um gráfico de barras com base na contagem de turnos por colaborador.

    Parâmetros:
    - tabela: DataFrame com os colaboradores nas linhas e dias nas colunas.
    - titulo: Título do gráfico.

    Retorna:
    - Figura matplotlib (plt.Figure)
    """
    # Contar células não nulas (i.e., turnos atribuídos) por colaborador
    contagens = tabela.notnull().sum(axis=1).sort_values(ascending=False)

    # Criar figura
    fig, ax = plt.subplots(figsize=(10, 6))
    contagens.plot(kind='bar', ax=ax)

    # Estilização
    ax.set_title(titulo)
    ax.set_xlabel("Colaborador")
    ax.set_ylabel("Nº de Turnos")
    ax.grid(True, linestyle="--", alpha=0.5)

    plt.tight_layout()
    return fig
