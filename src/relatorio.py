import pandas as pd

def _ajustar_largura(planilha):

    for coluna in planilha.columns:
        maior = max(len(str(celula.value)) if celula.value is not None else 0 for celula in coluna)
        planilha.column_dimensions[coluna[0].column_letter].width = min(maior + 2, 30)


def exportar_excel(plano, tab_recursos, tab_produtos, varredura, parametros, caminho):

    producao = plano.merge(
        tab_produtos[["produto", "situacao", "custo_reduzido"]], on="produto"
    ).round(2)

    tabela_parametros = pd.DataFrame(
        {"parametro": list(parametros.keys()), "valor": list(parametros.values())}
    )

    with pd.ExcelWriter(caminho, engine="openpyxl") as escritor:

        producao.to_excel(escritor, sheet_name="Plano de producao", index=False)
        tab_recursos.round(2).to_excel(escritor, sheet_name="Recursos", index=False)
        varredura.round(2).to_excel(escritor, sheet_name="Varredura acabamento", index=False)
        tabela_parametros.to_excel(escritor, sheet_name="Parametros", index=False)

        for planilha in escritor.book.worksheets:
            _ajustar_largura(planilha)