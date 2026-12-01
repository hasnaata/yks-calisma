import sys; sys.path.insert(0, "tools")
from cizim import *
from matplotlib.patches import Rectangle, FancyBboxPatch

# Aynı boy ve kalınlıkta K, L, M çubuklarının alt uçları 80 °C'lik suda. 5 dakika sonra üst uçtaki termometreler: K 45, L 32, M 24 °C.
fig, ax = sekil(5.4, 3.8)
ax.axis("off"); ax.set_aspect("equal")
ax.set_xlim(-0.5, 11.0); ax.set_ylim(-0.4, 7.4)
ax.add_patch(Rectangle((0, 0), 10.5, 1.6, facecolor=KIRMIZI_ACIK, edgecolor="none"))
ax.plot([0, 0, 10.5, 10.5], [2.0, 0, 0, 2.0], color=YAZI, lw=2.5)
ax.text(10.2, 0.55, "80 °C su", ha="right", fontsize=11, color=KIRMIZI)
for x, ad, T, r in ((2, "K", 45, SOLUK), (4.5, "L", 32, SOLUK), (7, "M", 24, SOLUK)):
    ax.add_patch(Rectangle((x - 0.18, 0.6), 0.36, 4.6, color=r))
    ax.text(x - 0.45, 3.0, ad, ha="right", fontsize=14, weight="bold")
    ax.add_patch(FancyBboxPatch((x - 0.8, 5.35), 1.6, 0.85, boxstyle="round,pad=0.05", facecolor="white", edgecolor=MAVI, lw=1.5))
    ax.text(x, 5.77, f"{T} °C", ha="center", va="center", fontsize=12, color=MAVI)
ax.text(5.25, 6.8, "5 dakika sonra üst uçların sıcaklığı", ha="center", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
