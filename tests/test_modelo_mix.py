import pytest
from src.carregar_dados import carregar
from src.modelo_mix import resolver_mix, resolver_pl


def test_exemplo_do_pdf():
    # max 40x1 + 30x2 | 2x1 + x2 <= 100, x1 + x2 <= 80, 0 <= x1 <= 40
    solucao = resolver_pl(
        c=[40, 30],
        A=[[2, 1], [1, 1]],
        b=[100, 80],
        limites=[(0, 40), (0, None)],
    )
    assert solucao["x"] == pytest.approx([20, 60])
    assert solucao["Z"] == pytest.approx(2600)


def test_problema_inviavel_gera_erro():
    # x precisa ser pelo menos 5, mas x <= 1 nas restrições
    with pytest.raises(ValueError):
        resolver_pl(c=[1], A=[[1]], b=[1], limites=[(5, 10)])


def test_mix_da_fabrica():
    produtos, recursos = carregar("data")
    plano, solucao = resolver_mix(produtos, recursos)
    assert solucao["Z"] == pytest.approx(61625)
    assert plano["lucro"].sum() == pytest.approx(solucao["Z"])
    # nenhuma produção fora dos limites de demanda
    assert (plano["producao"] >= plano["demanda_min"] - 1e-6).all()
    assert (plano["producao"] <= plano["demanda_max"] + 1e-6).all()