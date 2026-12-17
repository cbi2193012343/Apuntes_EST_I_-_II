"""Genera las figuras didácticas de los apéndices de R y Python."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


ROOT = Path(__file__).resolve().parents[1]
DESTINO = ROOT / "Ilustraciones"
AZUL = "#1e467d"
VERDE = "#147846"
ROJO = "#b42828"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": "white",
})


def guardar(fig, nombre):
    fig.savefig(DESTINO / f"{nombre}.pdf", bbox_inches="tight")
    fig.savefig(DESTINO / f"{nombre}.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def histograma():
    minutos = np.array([4, 6, 7, 9, 10, 12, 14, 15, 17, 18, 21, 23])
    limites = np.array([0, 10, 20, 30])
    frecuencia, _ = np.histogram(minutos, bins=limites)
    fig, ax = plt.subplots(figsize=(6.5, 2.8))
    ax.bar(limites[:-1], frecuencia, width=np.diff(limites), align="edge",
           color=AZUL, edgecolor="white", linewidth=2)
    for izquierda, f in zip(limites[:-1], frecuencia):
        ax.text(izquierda + 5, f + .14, str(f), ha="center", color=AZUL,
                fontweight="bold")
    ax.set(xlim=(0, 30), ylim=(0, 7), xticks=limites,
           xlabel="Minutos de traslado al servicio", ylabel="Estudiantes")
    ax.grid(axis="y", alpha=.2)
    ax.set_axisbelow(True)
    guardar(fig, "apendice-histograma-traslados")


def exploracion():
    tiempos = np.array([12, 14, 14, 16, 18, 20, 22, 44])
    fig, ax = plt.subplots(figsize=(6.5, 2.4))
    ax.boxplot(tiempos, orientation="horizontal", positions=[0], widths=.35,
               patch_artist=True, boxprops={"facecolor": "#dce9fa", "edgecolor": AZUL},
               medianprops={"color": VERDE, "linewidth": 2},
               whiskerprops={"color": AZUL}, capprops={"color": AZUL},
               flierprops={"marker": "o", "markerfacecolor": ROJO,
                           "markeredgecolor": ROJO})
    ax.scatter(tiempos[:-1], [-.08, -.07, .07, -.08, .08, -.08, .08],
               s=24, color=AZUL, zorder=3)
    ax.annotate("44 min confirmados", xy=(44, 0), xytext=(30, .31),
                arrowprops={"arrowstyle": "->", "color": ROJO}, color=ROJO)
    ax.set(xlim=(8, 48), ylim=(-.45, .5), yticks=[],
           xlabel="Tiempo de espera en el centro comunitario (minutos)")
    ax.grid(axis="x", alpha=.2)
    ax.set_axisbelow(True)
    guardar(fig, "apendice-eda-espera")


def normal_chebyshev():
    media, desviacion = 30, 5
    x = np.linspace(10, 50, 600)
    y = norm.pdf(x, loc=media, scale=desviacion)
    fig, ax = plt.subplots(figsize=(6.5, 2.8))
    ax.plot(x, y, color=AZUL, linewidth=2)
    dentro = (x >= 20) & (x <= 40)
    ax.fill_between(x[dentro], y[dentro], color="#8fc9ab", alpha=.85)
    ax.axvline(20, color=VERDE, linestyle="--", linewidth=1)
    ax.axvline(40, color=VERDE, linestyle="--", linewidth=1)
    ax.set_title("Modelo normal: 95.45 % · Chebyshev: al menos 75 %",
                 color=AZUL, fontsize=10, pad=8)
    ax.set(xlim=(10, 50), ylim=(0, .092), xticks=[20, 25, 30, 35, 40],
           yticks=[], xlabel="Minutos de traslado diario")
    guardar(fig, "apendice-normal-chebyshev")


def zonas():
    tabla = np.array([[30, 10], [20, 40]])
    porcentajes = 100 * tabla / tabla.sum(axis=1, keepdims=True)
    fig, ax = plt.subplots(figsize=(6.5, 2.8))
    x = np.arange(2)
    for indice, (etiqueta, color) in enumerate((("Sí", AZUL), ("No", VERDE))):
        barras = ax.bar(x + (indice - .5) * .35, porcentajes[:, indice],
                        width=.35, label=etiqueta, color=color)
        for barra in barras:
            ax.text(barra.get_x() + barra.get_width()/2, barra.get_height()+1,
                    f"{barra.get_height():.1f} %", ha="center", fontsize=9)
    ax.set(xticks=x, xticklabels=["Zona A", "Zona B"], ylim=(0, 86),
           ylabel="Porcentaje dentro de cada zona")
    ax.legend(title="Recibió orientación", frameon=False, ncol=2,
              loc="upper center", bbox_to_anchor=(.5, 1.28))
    fig.subplots_adjust(top=.78)
    ax.grid(axis="y", alpha=.2)
    ax.set_axisbelow(True)
    guardar(fig, "apendice-orientacion-zonas")


if __name__ == "__main__":
    DESTINO.mkdir(parents=True, exist_ok=True)
    histograma()
    exploracion()
    normal_chebyshev()
    zonas()
