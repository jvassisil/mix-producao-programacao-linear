import pandas as pd

COLUNAS_PRODUTOS = ["produto", "preco", "custo_variavel", "demanda_min", "demanda_max"] #Colunas obrigatorias
COLUNAS_RECURSOS = ["recurso", "disponibilidade"] #Colunas obrigatorias


def carregar(pasta="data"):
    """
    Responsavel por carregar e validar os dados gerados, podem ser adaptada também para fazer a mesma coisa para dados externos.
    """

    #Lendo os arquivos CSV
    produtos = pd.read_csv(f"{pasta}/produtos.csv")
    recursos = pd.read_csv(f"{pasta}/recursos.csv")

    #Verificação do primeiro arquivo CSV "produtos"
    faltando = [col for col in COLUNAS_PRODUTOS if col not in produtos.columns]
    if faltando:
        raise ValueError(f"Colunas ausentes em produtos.csv: {faltando}")

    #Verificação do segundo arquivo CSV "recursos"
    faltando = [col for col in COLUNAS_RECURSOS if col not in recursos.columns]
    if faltando:
        raise ValueError(f"Colunas ausentes em recursos.csv: {faltando}")

    # cada recurso precisa ter uma coluna de consumo na tabela de produtos
    sem_consumo = [r for r in recursos["recurso"] if r not in produtos.columns]
    if sem_consumo:
        raise ValueError(f"Recursos sem coluna de consumo em produtos.csv: {sem_consumo}")

    if (produtos["demanda_min"] > produtos["demanda_max"]).any():
        raise ValueError("Existe produto com demanda_min maior que demanda_max.")

    if (recursos["disponibilidade"] <= 0).any():
        raise ValueError("A disponibilidade dos recursos deve ser positiva.")

    # As demandas mínimas precisam caber nos recursos, senão o problema é inviável
    consumo_minimo = produtos[list(recursos["recurso"])].T.dot(produtos["demanda_min"])
    estourados = [r for r, uso in zip(recursos["recurso"], consumo_minimo.values)
                  if uso > recursos.set_index("recurso").loc[r, "disponibilidade"]]
    if estourados:
        raise ValueError(f"As demandas mínimas já estouram os recursos: {estourados}")

    produtos["margem"] = produtos["preco"] - produtos["custo_variavel"] # Calculo da margem de cada produto

    return produtos, recursos # Retornando os resultados / os dados dos aruivos csv

