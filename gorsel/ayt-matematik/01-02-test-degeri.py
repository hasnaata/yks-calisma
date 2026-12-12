import sys; sys.path.insert(0, "tools")
from cizim import *

# Üst: f(x) = (x + 1)(x − 3): + − +.   Alt: g(x) = (x − 2)²(x + 1): − + +  (2'de işaret değişmez).
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.0, 3.2))
for ax, kok, isaret, ad in ((a1, (-1, 3), ("+", "−", "+"), "f(x) = (x + 1)(x − 3)"),
                            (a2, (-1, 2), ("−", "+", "+"), "g(x) = (x − 2)²(x + 1)")):
    sayi_dogrusu(ax, -3, 5, isaretler=list(kok))
    ax.set_ylim(-1, 1.3)
    for r in kok: ax.plot(r, 0, "o", color=YAZI, markersize=6, zorder=5)
    orta = [(-3 + kok[0]) / 2, (kok[0] + kok[1]) / 2, (kok[1] + 5) / 2]
    for xp, s in zip(orta, isaret):
        ax.text(xp, 0.35, s, ha="center", va="bottom", fontsize=20, fontweight="bold", color=YESIL if s == "+" else KIRMIZI)
    ax.text(-3.55, 0.95, ad, fontsize=12, color=MAVI, va="center")
a2.text(2, 0.9, "çift katlı kök", fontsize=11, color=SARI, ha="center")
fig.tight_layout(h_pad=0.6)
kaydet(fig, __file__)
