import numpy as np
import pytest
from src.carregar_dados import carregar
from src.modelo_mix import montar_modelo, resolver_pl, resolver_mix
from src.sensibilidade import custos_reduzidos, precos_sombra


def test_precos_sombra_do_exemplo_do_pdf():
    solucao = resolver_pl([40, 30], [[2, 1], [1, 1]], [100, 80], [(0, 40), (0, None)])
    assert precos_sombra(solucao) == pytest.approx([10, 20])


def test_dualidade_no_exemplo_do_pdf():
    # sem limites ativos, o mínimo de soma(b*y) é igual ao máximo de Z
    solucao = resolver_pl([40, 30], [[2, 1], [1, 1]], [100, 80], [(0, 40), (0, None)])
    y = precos_sombra(solucao)
    assert np.dot([100, 80], y) == pytest.approx(solucao["Z"])


def test_dualidade_na_fabrica():
    produtos, recursos = carregar("data")
    _, solucao = resolver_mix(produtos, recursos)
    c, A, b, _ = montar_modelo(produtos, recursos)
    y = precos_sombra(solucao)
    d = custos_reduzidos(c, A, y)
    # Z = soma(b*y) + soma(d*x): produtos nos limites de demanda carregam o resto
    assert np.dot(b, y) + np.dot(d, solucao["x"]) == pytest.approx(solucao["Z"])


def test_varredura_contem_o_ponto_atual_e_nunca_diminui():
    from src.sensibilidade import varrer_recurso

    produtos, recursos = carregar("data")
    v = varrer_recurso(produtos, recursos, "acabamento_h", [300, 400, 500, 600, 650, 700])
    assert v.loc[v["disponibilidade"] == 650, "lucro_maximo"].iloc[0] == pytest.approx(61625)
    assert (v["lucro_maximo"].diff().dropna() >= -1e-6).all()


def test_preco_sombra_e_a_inclinacao_da_curva():
    from src.sensibilidade import varrer_recurso

    produtos, recursos = carregar("data")
    v = varrer_recurso(produtos, recursos, "acabamento_h", [600, 601])
    ganho = v["lucro_maximo"].iloc[1] - v["lucro_maximo"].iloc[0]
    assert ganho == pytest.approx(v["preco_sombra"].iloc[0])


def test_varredura_ignora_valores_inviaveis():
    from src.sensibilidade import varrer_recurso

    produtos, recursos = carregar("data")
    v = varrer_recurso(produtos, recursos, "acabamento_h", [100, 650])
    assert list(v["disponibilidade"]) == [650]