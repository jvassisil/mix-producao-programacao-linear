import matplotlib
matplotlib.use("Agg")
import os
import numpy as np
from src.carregar_dados import carregar
from src.graficos import plot_sensibilidade_recurso
from src.modelo_mix import resolver_mix
from src.relatorio import exportar_excel
from src.sensibilidade import tabela_produtos, tabela_recursos, varrer_recurso


def main():
    os.makedirs("docs", exist_ok=True)
    produtos, recursos = carregar()
    plano, solucao = resolver_mix(produtos, recursos)

    print("Plano de produção:")
    print(plano.round(2))
    print("\nLucro máximo (Z): R$", round(solucao["Z"], 2))

    tab_recursos = tabela_recursos(produtos, recursos, solucao)
    tab_produtos = tabela_produtos(produtos, recursos, solucao)

    print("\nRecursos (preço-sombra e folga):")
    print(tab_recursos.round(2))
    print("\nProdutos (situação e custo reduzido):")
    print(tab_produtos.round(2))

    # varredura: quanto vale ampliar (ou perder) horas de acabamento
    atual = recursos.set_index("recurso").loc["acabamento_h", "disponibilidade"]
    varredura = varrer_recurso(produtos, recursos, "acabamento_h", np.arange(200, 801, 5))

    plot_sensibilidade_recurso(varredura, "acabamento_h", atual, "docs/sensibilidade_acabamento.png")
    print("\nLucro máximo com 650 h:", round(varredura.loc[varredura["disponibilidade"] == 650, "lucro_maximo"].iloc[0], 2))
    print("Lucro máximo com 800 h:", round(varredura["lucro_maximo"].iloc[-1], 2))

    parametros = {
        "Solver": "scipy.optimize.linprog (HiGHS)",
        "Lucro máximo (R$)": round(solucao["Z"], 2),
        "Recurso da varredura": "acabamento_h",
        "Faixa da varredura (h)": "200 a 800, passo 5",
        "Dados": "sintéticos (gerados por data/gerar_dados.py)",
    }
    exportar_excel(plano, tab_recursos, tab_produtos, varredura, parametros,
                   "docs/relatorio_mix_producao.xlsx")
    
    print("\nRelatório salvo em docs/relatorio_mix_producao.xlsx")


if __name__ == "__main__":
    main()