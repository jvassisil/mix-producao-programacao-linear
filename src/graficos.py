import matplotlib.pyplot as plt


def plot_sensibilidade_recurso(varredura, nome, atual, caminho=None):

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7), sharex=True, gridspec_kw={"height_ratios": [2,1]})

    ax1.plot(varredura["disponibilidade"], varredura["lucro_maximo"], color="#1f4e79", linewidth=2)
    ax1.axvline(atual, color="#c0392b", linestyle="--", linewidth=1, label=f"Disponibilidade atual ({atual:g})")
    ax1.set_ylabel("Lucro máximo (R$)")
    ax1.set_title(f"Quanto vale ampliar o recurso {nome}?")
    ax1.legend(loc="lower right")

    ax2.step(varredura["disponibilidade"], varredura["preco_sombra"], where="mid", color="#e69f00", linewidth=2)
    ax2.axvline(atual, color="#c0392b", linestyle="--", linewidth=1)
    ax2.set_ylabel("Preço-sombra (R$ por unidade)")
    ax2.set_xlabel(f"Disponibilidade de {nome}")

    fig.tight_layout()
    if caminho:
        fig.savefig(caminho, dpi=150)

    return fig
