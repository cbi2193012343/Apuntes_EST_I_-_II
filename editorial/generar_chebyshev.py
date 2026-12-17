"""Genera la comparación gráfica de Chebyshev para el capítulo 7."""

from pathlib import Path
import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


out = Path(__file__).resolve().parents[1] / "Ilustraciones"
blue = "#214a7b"
teal = "#207f84"
orange = "#ba6533"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
    }
)

fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.0))
x = np.linspace(-4, 4, 1001)
normal = np.exp(-x * x / 2) / math.sqrt(2 * math.pi)
axes[0].plot(x, normal, color=blue, linewidth=2.2)
axes[0].fill_between(x, normal, where=np.abs(x) < 2, color=teal, alpha=0.48)
axes[0].set_ylim(0, 0.46)
axes[0].set_ylabel("Densidad")
axes[0].set_title("Modelo normal: 95.45% en el intervalo")

extreme = math.sqrt(25 / 6)
values = np.array([-extreme, 0, extreme])
probabilities = np.array([0.12, 0.76, 0.12])
axes[1].bar(values, probabilities, width=0.43, color=[orange, teal, orange], edgecolor=blue)
for value, probability in zip(values, probabilities):
    axes[1].text(value, probability + 0.025, f"{probability:.0%}", ha="center")
axes[1].set_ylim(0, 0.88)
axes[1].set_ylabel("Probabilidad de cada valor")
axes[1].set_title("Otro modelo: 76% en el intervalo")

for ax in axes:
    ax.axvline(-2, color="#536372", linestyle="--", linewidth=1)
    ax.axvline(2, color="#536372", linestyle="--", linewidth=1)
    ax.set_xlim(-3.5, 3.5)
    ax.set_xticks([-3, -2, -1, 0, 1, 2, 3])
    ax.set_xlabel("Distancia a la media en desviaciones estándar")
    ax.grid(axis="y", color="#dce4e9", linewidth=0.7)
    ax.set_axisbelow(True)

fig.tight_layout(w_pad=2)
fig.savefig(out / "07-chebyshev.pdf", bbox_inches="tight", pad_inches=0.12)
fig.savefig(out / "07-chebyshev.png", dpi=180, bbox_inches="tight", pad_inches=0.12)
plt.close(fig)
