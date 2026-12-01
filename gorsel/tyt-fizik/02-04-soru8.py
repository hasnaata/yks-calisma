import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: üç öğrencinin çizimi. I: su-cam (yükselir, çukur); II: cıva-cam (alçalır, tümsek);
# III: su-cam, iki boru; kalın boruda su ince borudakinden YÜKSEK çizilmiş (hatalı çizim).
fig, axs = plt.subplots(1, 3, figsize=(6.4, 3.0))
renk = {"Su": (MAVI_ACIK, MAVI), "Cıva": ("#d5d8dd", "#555b66")}
seviye, duvar = 12, 0.6
cizimler = [("I", "Su", [(12, 3, 7)]), ("II", "Cıva", [(12, 3, -3.5)]), ("III", "Su", [(7, 2, 3), (16, 5, 7)])]
for ax, (no, ad, borular) in zip(axs, cizimler):
    ax.set_aspect("equal"); ax.axis("off")
    dolgu, kenar = renk[ad]
    ax.add_patch(patches.Rectangle((0, 0), 24, seviye, facecolor=dolgu, edgecolor="none"))
    ax.plot([0, 0, 24, 24], [20, 0, 0, 20], color=SOLUK, lw=2)
    ax.plot([0, 24], [seviye, seviye], color=kenar, lw=1.2)
    for x, d, h in borular:
        r = d / 2; ust = seviye + h
        ax.add_patch(patches.Rectangle((x - r, 2), d, 27, facecolor="white", edgecolor="none", zorder=2))
        t = np.linspace(-1, 1, 60)
        yuz = ust + (0.5 if ad == "Su" else -0.5) * r * (t**2 - 0.5)
        ax.fill_between(x + r * t, 2, yuz, facecolor=dolgu, edgecolor="none", zorder=3)
        ax.plot(x + r * t, yuz, color=kenar, lw=1.4, zorder=4)
        for s in (-1, 1):
            ax.add_patch(patches.Rectangle((x + s * r - (duvar if s < 0 else 0), 2), duvar, 27,
                                           facecolor="#cfd8de", edgecolor=SOLUK, lw=0.8, zorder=5))
    ax.text(12, -2.5, f"{no}. {ad}", ha="center", va="top", fontsize=12.5, color=kenar, fontweight="bold")
    ax.set_xlim(-1.5, 25.5); ax.set_ylim(-7, 30)
fig.subplots_adjust(wspace=0.1)
kaydet(fig, __file__)
