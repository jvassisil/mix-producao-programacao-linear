import numpy as np
from scipy.optimize import linprog


def montar_modelo(produtos, recursos): #Pasando os dois arquivos csv como parâmetro
    """Converte as tabelas nas peças do modelo: c, A, b e limites."""

    c = produtos["margem"].to_numpy() # Converte os valores da coluna em um arry
    A = produtos[list(recursos["recurso"])].T.to_numpy() # Converte os valores da coluna em um arry
    b = recursos["disponibilidade"].to_numpy() # Converte os valores da coluna em um arry
    limites = list(zip(produtos["demanda_min"], produtos["demanda_max"]))
 
    return c, A, b, limites #Retornando resultados


def resolver_pl(c, A, b, limites):
    """Maximiza c·x sujeito a A·x <= b e aos limites de cada variável."""

    bruto = linprog(-np.array(c), A_ub=A, b_ub=b, bounds=limites, method="highs")
    if bruto.status != 0:  # Verificação validando o status
        raise ValueError(f"O solver não encontrou solução ótima: {bruto.message}")
    
    return {"x": bruto.x, "Z": -bruto.fun, "bruto": bruto}


def resolver_mix(produtos, recursos):
    """Resolve o mix de produção e devolve o plano em forma de tabela."""

    c, A, b, limites = montar_modelo(produtos, recursos)
    solucao = resolver_pl(c, A, b, limites)

    plano = produtos[["produto", "margem", "demanda_min", "demanda_max"]].copy()
    plano["producao"] = solucao["x"]
    plano["lucro"] = plano["producao"] * plano["margem"]
    
    return plano, solucao

