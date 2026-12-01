import sys; sys.path.insert(0, "tools")
from cizim import *

# Bohr modeli: soğurma (temel hâl -> uyarılmış hâl) ve yayma (uyarılmış hâl -> temel hâl)
fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.6))
R = (0.7, 1.25, 1.8)  # K, L, M yörüngeleri (şematik)

def atom(ax, baslik, alt):
    ax.set_xlim(-2.3, 2.3); ax.set_ylim(-2.75, 2.6); ax.set_aspect("equal"); ax.axis("off")
    for r, ad in zip(R, ("K", "L", "M")):
        ax.add_patch(patches.Circle((0, 0), r, facecolor="none", edgecolor=SOLUK, lw=1.1))
        ax.text(-r * 0.71 - 0.2, -r * 0.71 - 0.2, ad, fontsize=10, color=SOLUK, ha="center", va="center")
    ax.add_patch(patches.Circle((0, 0), 0.2, facecolor=KIRMIZI, edgecolor=KIRMIZI, zorder=4))
    ax.text(0, 0, "+", ha="center", va="center", fontsize=10, color="white", fontweight="bold", zorder=5)
    ax.text(0, 2.25, baslik, ha="center", fontsize=11, fontweight="bold")
    ax.text(0, -2.3, alt, ha="center", va="top", fontsize=10, color=SOLUK)

def elektron(ax, x, y, soluk=False):
    ax.add_patch(patches.Circle((x, y), 0.14, facecolor="white" if soluk else MAVI_ACIK,
                                edgecolor=CIZGI if soluk else MAVI, lw=1.2, ls="--" if soluk else "-", zorder=6))
    if not soluk: ax.text(x, y - 0.01, "−", ha="center", va="center", fontsize=9, color=MAVI, fontweight="bold", zorder=7)

# Sol: enerji alır, K'den M'ye çıkar
ax = axs[0]; atom(ax, "Enerji alır (soğurma)", "temel hâl → uyarılmış hâl")
elektron(ax, R[0] * 0.71, R[0] * 0.71, soluk=True); elektron(ax, R[2] * 0.71, R[2] * 0.71)
ax.annotate("", xy=(R[2] * 0.71 - 0.12, R[2] * 0.71 - 0.12), xytext=(R[0] * 0.71 + 0.12, R[0] * 0.71 + 0.12),
            arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2))
ax.text(1.95, -0.3, "ısı", color=KIRMIZI, fontsize=11, ha="center")
ax.annotate("", xy=(1.0, 0.65), xytext=(1.9, 0.05), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.4, ls="--"))

# Sağ: M'den K'ye iner, ışık yayar
ax = axs[1]; atom(ax, "Işık yayar (yayma)", "uyarılmış hâl → temel hâl")
elektron(ax, R[2] * 0.71, R[2] * 0.71, soluk=True); elektron(ax, R[0] * 0.71, R[0] * 0.71)
ax.annotate("", xy=(R[0] * 0.71 + 0.12, R[0] * 0.71 + 0.12), xytext=(R[2] * 0.71 - 0.12, R[2] * 0.71 - 0.12),
            arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2))
t = np.linspace(0, 1, 200)
x = 0.75 + 1.3 * t; y = -0.35 - 0.9 * t + 0.12 * np.sin(2 * np.pi * 6 * t)
ax.plot(x, y, color=SARI, lw=1.8)
ax.annotate("", xy=(x[-1] + 0.12, y[-1] - 0.08), xytext=(x[-1], y[-1]), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.8))
ax.text(1.55, -0.35, "ışık", color=SARI, fontsize=11, ha="left")

fig.tight_layout(w_pad=0.6)
kaydet(fig, __file__)
