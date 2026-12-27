# Otimização do mix de produção com programação linear

Projeto em Python que decide **quanto produzir de cada produto** para maximizar o lucro de uma fábrica de móveis com recursos limitados, e mostra **quanto vale ampliar cada recurso**.

> Os dados são **sintéticos** (`data/gerar_dados.py`). O objetivo é demonstrar o método, não representar uma empresa real.

## O problema

Uma fábrica produz 6 produtos (mesa, cadeira, estante, armário, escrivaninha e rack) com 4 recursos limitados: horas de marcenaria, horas de acabamento, madeira (m²) e horas de mão de obra. Cada produto tem uma margem de contribuição e limites de demanda (mínimo e máximo). Quanto produzir de cada um?

## Modelo

```
Variáveis:   x_j = quantidade produzida do produto j
Maximizar:   Z = Σ c_j · x_j                 (c_j = preço − custo variável)
Sujeito a:   Σ a_ij · x_j ≤ b_i              (a_ij = consumo do recurso i; b_i = disponibilidade)
             L_j ≤ x_j ≤ U_j                 (demanda mínima e máxima)

Preço-sombra do recurso i:    y_i = variação de Z por unidade extra de b_i
Custo reduzido do produto j:  d_j = c_j − Σ y_i · a_ij
Dualidade:                    Z = Σ b_i · y_i + Σ d_j · x_j
```

Resolvido com `scipy.optimize.linprog` (solver HiGHS). Como o `linprog` só minimiza, o modelo minimiza `−Z`.

## Resultados

**Plano ótimo (lucro máximo de R$ 61.625):**

| Produto | Produção | Situação |
|---|---|---|
| Mesa de jantar | 50 | no máximo de demanda |
| Cadeira | 250 | no máximo de demanda |
| Estante | 62,5 | intermediário |
| Armário | 12,5 | intermediário |
| Escrivaninha | 12,5 | intermediário |
| Rack de TV | 0 | no mínimo |

**Recursos:**

| Recurso | Folga | Preço-sombra |
|---|---|---|
| Marcenaria | 0 | R$ 5 por hora |
| Acabamento | 0 | R$ 62 por hora |
| Madeira | 0 | R$ 10 por m² |
| Mão de obra | 194 h | R$ 0 |

### Como interpretar

- **Maior margem unitária não significa produzir mais.** O armário tem a maior margem (R$ 450), mas consome muita marcenaria e madeira, e fica longe do máximo. A cadeira (R$ 90) vai ao máximo porque rende mais por hora de recurso escasso.
- **Três gargalos.** Marcenaria, acabamento e madeira estão esgotados. A mão de obra tem folga de 194 horas, então ampliá-la não aumenta o lucro.
- **O preço-sombra é marginal.** O acabamento tem preço-sombra de R$ 62 por hora, mas só numa faixa estreita (cerca de 642 a 652 h). A varredura mostra que ampliar o acabamento acima de 650 h rende no máximo R$ 111 no total.

![Sensibilidade do acabamento](docs/sensibilidade_acabamento.png)

## Estrutura

```
main.py                  orquestra o fluxo
data/gerar_dados.py      gera produtos.csv e recursos.csv
src/carregar_dados.py    leitura e validação dos CSVs
src/modelo_mix.py        monta e resolve o modelo
src/sensibilidade.py     preços-sombra, custos reduzidos e varredura de um recurso
src/graficos.py          gráfico de sensibilidade
src/relatorio.py         relatório em Excel
tests/                   testes com pytest
docs/                    gráfico e relatório gerados
```

## Como rodar

```
pip install -r requirements.txt
python data/gerar_dados.py
python main.py
python -m pytest
```

## Limitações e extensões possíveis

- Modelo de um único período, com variáveis contínuas (não exige quantidades inteiras).
- Margens, consumos e demandas são constantes e conhecidas.
- Extensões: planejamento agregado de 12 meses e gráfico da região viável com duas variáveis.