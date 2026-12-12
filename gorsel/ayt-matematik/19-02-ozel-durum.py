import sys; sys.path.insert(0, "tools")
from cizim import *

# 1) Kırılma noktası: türev yok, yerel maksimum var. 2) x₀'da tanımsız: ekstremum yok. 3) Sıçrama: f(x₀) aşağıda, yerel minimum.
fig, axs = plt.subplots(1, 3, figsize=(6.5, 2.9))
for ax in axs:
    eksenler(ax, x=(-0.5, 4.3), y=(-0.6, 4.3), izgara=False); ax.set_xticks([]); ax.set_yticks([])
    ax.text(2, -0.15, "x₀", ha="center", va="top", fontsize=12)
a1, a2, a3 = axs
x1 = np.linspace(0.3, 2, 100); x2 = np.linspace(2, 3.8, 100)
a1.plot(x1, 3.3 - 1.6 * (2 - x1)**0.6 * 1.0, color=MAVI); a1.plot(x2, 3.3 - 1.4 * (x2 - 2)**0.6, color=MAVI)
nokta(a1, 2, 3.3, renk=MAVI); a1.plot([2, 2], [0, 3.3], ":", color=SOLUK, lw=1)
a1.set_title("Kırılma: maks. var", color=YESIL, fontsize=11.5, pad=16)
a2.plot(x1, 3.0 - 1.4 * (2 - x1)**0.6, color=MAVI); a2.plot(x2, 3.0 - 1.4 * (x2 - 2)**0.6, color=MAVI)
nokta(a2, 2, 3.0, renk=MAVI, dolu=False); a2.plot([2, 2], [0, 2.9], ":", color=SOLUK, lw=1)
a2.set_title("Tanımsız: yok", color=KIRMIZI, fontsize=11.5, pad=16)
x1 = np.linspace(0.3, 2, 50); a3.plot(x1, 2.9 - 0.75 * x1, color=MAVI)
x2 = np.linspace(2, 3.6, 100); a3.plot(x2, 2.4 + 0.9 * (x2 - 2)**1.6, color=MAVI)
nokta(a3, 2, 1.4, renk=MAVI); nokta(a3, 2, 2.4, renk=MAVI, dolu=False); a3.plot([2, 2], [0, 1.4], ":", color=SOLUK, lw=1)
a3.set_title("Sıçrama: min. var", color=YESIL, fontsize=11.5, pad=16)
fig.tight_layout(w_pad=1.0)
kaydet(fig, __file__)
