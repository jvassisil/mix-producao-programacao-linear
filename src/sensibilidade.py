import numpy as np
import pandas as pd
from src.modelo_mix import resolver_mix


def precos_sombra(solucao):
    """y_i: quanto Z aumenta por unidade extra do recurso i."""

    return -solucao["bruto"].ineqlin.marginals


def custos_reduzidos(c, A, y):
    """d_j = c_j - soma(y_i * a_ij)."""

    return np.asarray(c) - np.asarray(A).T @ y


def tabela_recursos(produtos, recursos, solucao):

    nomes = list(recursos["recurso"])
    A = produtos[nomes].T.to_numpy()

    tabela = pd.DataFrame({
        "recurso": nomes,
        "disponibilidade": recursos["disponibilidade"].to_numpy(),
        "usado": A @ solucao["x"],
        "folga": solucao["bruto"].ineqlin.residual,
        "preco_sombra": precos_sombra(solucao),
    })

    tabela["gargalo"] = tabela["folga"] < 1e-6

    return tabela


def tabela_produtos(produtos, recursos, solucao):

    nomes = list(recursos["recurso"])
    A = produtos[nomes].T.to_numpy()
    x = solucao["x"]
    d = custos_reduzidos(produtos["margem"], A, precos_sombra(solucao))

    situacao = np.select(
        [np.isclose(x, produtos["demanda_max"]), np.isclose(x, produtos["demanda_min"])],
        ["no máximo", "no mínimo"],
        default="intermediário",
    )

    return pd.DataFrame({
        "produto": produtos["produto"],
        "margem": produtos["margem"],
        "producao": x,
        "situacao": situacao,
        "custo_reduzido": d,
    })


def varrer_recurso(produtos, recursos, nome, valores):
    """Resolve o mix para cada disponibilidade testada de um recurso."""

    linhas = []

    for valor in valores:
        variacao = recursos.copy()
        variacao["disponibilidade"] = variacao["disponibilidade"].astype(float)
        variacao.loc[variacao["recurso"] == nome, "disponibilidade"] = valor
        
        try:
            _, solucao = resolver_mix(produtos, variacao)
        except ValueError:
            continue  # disponibilidade tão baixa que o problema fica inviável
        indice = list(variacao["recurso"]).index(nome)
        linhas.append({
            "disponibilidade": valor,
            "lucro_maximo": solucao["Z"],
            "preco_sombra": precos_sombra(solucao)[indice],
        })

    return pd.DataFrame(linhas)