import sys; sys.path.insert(0, "tools")
from cizim import *

# a > 0 için üç durum: Δ > 0 (iki kök), Δ = 0 (çift katlı kök), Δ < 0 (kök yok).
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.9))
durumlar = [
    (lambda t: t**2 - 2.25, "Δ > 0", "iki farklı kök"),
    (lambda t: t**2, "Δ = 0", "çift katlı kök"),
    (lambda t: t**2 + 1.2, "Δ < 0", "gerçek kök yok"),
]
for ax, (f, bas, alt) in zip(axs, durumlar):
    ax.set_xlim(-2.6, 2.6); ax.set_ylim(-3.0, 5.2); ax.axis("off")
    ax.annotate("", xy=(2.6, 0), xytext=(-2.6, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.2))
    xs = np.linspace(-2.45, 2.45, 300); ys = f(xs)
    ax.fill_between(xs, ys, 0, where=ys > 0, color=YESIL_ACIK, interpolate=True)
    ax.fill_between(xs, ys, 0, where=ys < 0, color=KIRMIZI_ACIK, interpolate=True)
    ax.plot(xs, ys, color=MAVI)
    ax.set_title(bas, fontsize=14, color=YAZI, pad=4)
    ax.text(0, -2.75, alt, ha="center", va="center", fontsize=11, color=SOLUK)
axs[0].plot([-1.5, 1.5], [0, 0], "o", color=YAZI, markersize=6)
axs[0].text(-2.2, 0.6, "+", fontsize=20, color=YESIL, fontweight="bold", ha="center")
axs[0].text(2.2, 0.6, "+", fontsize=20, color=YESIL, fontweight="bold", ha="center")
axs[0].text(0, -1.3, "−", fontsize=20, color=KIRMIZI, fontweight="bold", ha="center", va="center")
axs[1].plot([0], [0], "o", color=YAZI, markersize=6)
axs[1].text(-1.7, 1.6, "+", fontsize=20, color=YESIL, fontweight="bold", ha="center")
axs[1].text(1.7, 1.6, "+", fontsize=20, color=YESIL, fontweight="bold", ha="center")
axs[2].text(1.95, 1.4, "+", fontsize=20, color=YESIL, fontweight="bold", ha="center")
fig.subplots_adjust(wspace=0.12)
kaydet(fig, __file__)
