import sys; sys.path.insert(0, "tools")
from cizim import *

# Paralel ışık demetindeki bir yüzey döndürülünce içinden geçen ışık akısı: 8 ışın, 4 ışın, 0 ışın.
fig, axs = plt.subplots(1, 3, figsize=(6.4, 3.0))
L = 1.2  # yüzeyin yarı uzunluğu
ys = np.array([-1.05, -0.75, -0.45, -0.15, 0.15, 0.45, 0.75, 1.05])
veri = [(90, 0, r"$\alpha = 0°$", r"$\Phi$"), (30, 60, r"$\alpha = 60°$", r"$\Phi/2$"), (0, 90, r"$\alpha = 90°$", "0")]
for ax, (yon, alfa, bas, sonuc) in zip(axs, veri):
    ax.axis("off"); ax.set_aspect("equal")
    for y in ys:
        ax.annotate("", xy=(2.9, y), xytext=(0, y), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.1))
    t = np.radians(yon)
    ax.plot([1.5 - L * np.cos(t), 1.5 + L * np.cos(t)], [-L * np.sin(t), L * np.sin(t)], color=MAVI, lw=4, zorder=4)
    n = np.radians(yon - 90)  # yüzeyin normali
    ax.annotate("", xy=(1.5 + 1.1 * np.cos(n), 1.1 * np.sin(n)), xytext=(1.5, 0),
                arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.4, ls="--"), zorder=5)
    ax.text(1.5 + 1.3 * np.cos(n), 1.3 * np.sin(n), "N", color=KIRMIZI, fontsize=11, ha="center", va="center")
    ax.set_title(bas, fontsize=12)
    ax.text(1.5, -1.75, "akı: " + sonuc, ha="center", va="top", fontsize=12, color=MAVI)
    ax.set_xlim(-0.1, 3.1); ax.set_ylim(-2.2, 1.7)
fig.subplots_adjust(wspace=0.05)
kaydet(fig, __file__)
