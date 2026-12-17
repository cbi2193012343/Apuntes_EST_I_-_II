"""Genera las figuras didácticas de forma e histogramas del libro."""

from pathlib import Path
import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


OUT = Path(__file__).resolve().parents[1] / "Ilustraciones"
BLUE = "#214a7b"
TEAL = "#207f84"
ORANGE = "#ba6533"
GRAY = "#536372"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
    }
)


def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight", pad_inches=0.12)
    fig.savefig(OUT / f"{name}.png", dpi=180, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)


x = np.linspace(-4.2, 4.2, 1201)
normal = np.exp(-x * x / 2) / math.sqrt(2 * math.pi)
g = np.maximum(2 * x + 4, 0)
right_skew = 2 * g**3 * np.exp(-g) / 6
right_skew[x < -2] = 0
left_skew = right_skew[::-1]

fig, axes = plt.subplots(1, 3, figsize=(10.8, 2.65), sharex=True, sharey=True)
for ax, y, title, color in zip(
    axes,
    (left_skew, normal, right_skew),
    ("Cola hacia valores bajos", "Simétrica", "Cola hacia valores altos"),
    (ORANGE, BLUE, TEAL),
):
    ax.plot(x, y, color=color, linewidth=2.2)
    ax.fill_between(x, y, color=color, alpha=0.16)
    ax.axvline(0, color=GRAY, linewidth=0.8, linestyle="--")
    ax.set_title(title, fontsize=9, pad=7)
    ax.set_xlim(-4, 4)
    ax.set_ylim(0, 0.49)
    ax.set_xticks([-4, -2, 0, 2, 4])
    ax.set_xlabel("Valor estandarizado")
axes[0].set_ylabel("Densidad")
fig.tight_layout(w_pad=1.4)
save(fig, "06-ejemplos-asimetria")

b = 1 / math.sqrt(2)
uniform = np.where(np.abs(x) <= math.sqrt(3), 1 / (2 * math.sqrt(3)), 0)
laplace = np.exp(-np.abs(x) / b) / (2 * b)
fig, axes = plt.subplots(1, 3, figsize=(10.8, 2.65), sharex=True, sharey=True)
for ax, y, title, color in zip(
    axes,
    (uniform, normal, laplace),
    ("Uniforme: exceso −1.2", "Normal: exceso 0", "Laplace: exceso 3"),
    (ORANGE, BLUE, TEAL),
):
    ax.plot(x, y, color=color, linewidth=2.2)
    ax.fill_between(x, y, color=color, alpha=0.16)
    ax.axvline(0, color=GRAY, linewidth=0.8, linestyle="--")
    ax.set_title(title, fontsize=9, pad=7)
    ax.set_xlim(-4, 4)
    ax.set_ylim(0, 0.76)
    ax.set_xticks([-4, -2, 0, 2, 4])
    ax.set_xlabel("Valor estandarizado")
axes[0].set_ylabel("Densidad")
fig.tight_layout(w_pad=1.4)
save(fig, "06-ejemplos-curtosis")


def histogram(name, edges, heights, counts, ylabel, ymax):
    fig, ax = plt.subplots(figsize=(8.2, 3.1))
    edges = np.asarray(edges, dtype=float)
    widths = np.diff(edges)
    ax.bar(
        edges[:-1],
        heights,
        width=widths,
        align="edge",
        color=TEAL,
        edgecolor=BLUE,
        linewidth=1.4,
        alpha=0.75,
    )
    for left, width, height, count in zip(edges[:-1], widths, heights, counts):
        ax.text(left + width / 2, height + ymax * 0.025, f"f = {count}", ha="center", fontsize=9)
    ax.set_xlim(edges[0], edges[-1])
    ax.set_ylim(0, ymax)
    ax.set_xticks(edges)
    ax.set_xlabel("Tiempo (minutos)")
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", color="#dce4e9", linewidth=0.7)
    ax.set_axisbelow(True)
    fig.tight_layout()
    save(fig, name)


histogram(
    "04-histograma-anchos-iguales",
    [0, 10, 20, 30],
    [0.4, 0.6, 0.2],
    [4, 6, 2],
    "Densidad de frecuencia (personas/min)",
    0.75,
)
histogram(
    "04-histograma-anchos-distintos",
    [0, 10, 30, 40],
    [1 / 30, 1 / 40, 1 / 60],
    [20, 30, 10],
    "Densidad relativa (1/min)",
    0.042,
)

print("Cuatro figuras guardadas en", OUT)
