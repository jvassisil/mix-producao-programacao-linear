import os
import pandas as pd

# Dados sintéticos de uma fábrica de móveis.
# São fixos de propósito: em programação linear, números sorteados podem gerar.
# um problema sem gargalo ou impossível. Esta tabela foi desenhada para que.
# alguns recursos limitem a produção e outros tenham folga.

produtos = pd.DataFrame({
    "produto": ["Mesa de jantar", "Cadeira", "Estante", "Armario", "Escrivaninha", "Rack de TV"],
    "preco": [900, 280, 650, 1400, 720, 540],
    "custo_variavel": [560, 190, 430, 950, 500, 380],
    # consumo de cada recurso por unidade produzida
    "marcenaria_h": [6.0, 1.5, 4.0, 9.0, 5.0, 3.5],
    "acabamento_h": [3.0, 1.0, 2.5, 5.0, 2.5, 2.0],
    "madeira_m2": [5.0, 1.2, 4.5, 9.5, 4.0, 3.0],
    "mao_obra_h": [8.0, 2.0, 6.0, 12.0, 6.5, 5.0],
    # limites de demanda do mês
    "demanda_min": [20, 60, 10, 5, 10, 0],
    "demanda_max": [50, 250, 70, 30, 50, 50],
})

recursos = pd.DataFrame({
    "recurso": ["marcenaria_h", "acabamento_h", "madeira_m2", "mao_obra_h"],
    "disponibilidade": [1100, 650, 1000, 1700],
    "unidade": ["horas", "horas", "m2", "horas"],
})

if __name__ == "__main__":
    
    os.makedirs("data", exist_ok=True)
    produtos.to_csv("data/produtos.csv", index=False)
    recursos.to_csv("data/recursos.csv", index=False)

    print(produtos)
    print()
    print(recursos)