import sys; sys.path.insert(0, "tools")
from cizim import *

# Celsius ve Kelvin ölçekleri yan yana, ölçekli: T(K) = t(°C) + 273
fig, ax = sekil(5.2, 4.6)
ax.set_xlim(0, 10); ax.set_ylim(-300, 430); ax.axis("off")
xc, xk = 3.0, 7.0
for x, ad in ((xc, "Celsius (°C)"), (xk, "Kelvin (K)")):
    ax.add_patch(patches.FancyBboxPatch((x - 0.35, -285), 0.7, 680, boxstyle="round,pad=0.05,rounding_size=0.3",
                                        facecolor="white", edgecolor=SOLUK, lw=1.4))
    ax.text(x, 408, ad, ha="center", fontsize=12.5, fontweight="bold")
satirlar = [(-273, "Mutlak sıfır", SOLUK), (0, "Su donar", MAVI), (25, "Oda", YESIL), (100, "Su kaynar", KIRMIZI)]
for t, ad, renk in satirlar:
    ax.plot([xc + 0.35, xk - 0.35], [t, t], color=renk, lw=1, ls="--")
    ax.plot([xc - 0.55, xc + 0.35], [t, t], color=renk, lw=2)
    ax.plot([xk - 0.35, xk + 0.55], [t, t], color=renk, lw=2)
    dy = 14 if t == 25 else (-14 if t == 0 else 0)
    ax.text(xc - 0.7, t + dy, f"{t}".replace("-", "−"), ha="right", va="center", fontsize=12, color=renk)
    ax.text(xk + 0.7, t + dy, f"{t + 273}", ha="left", va="center", fontsize=12, color=renk)
    ax.text(5.0, t + dy + (0 if t in (0, 25) else 0), ad, ha="center", va="bottom" if t != 0 else "top",
            fontsize=10.5, color=renk, bbox=dict(facecolor="white", edgecolor="none", pad=1))
ax.text(5.0, -110, "+273", ha="center", fontsize=13, color=YAZI, fontweight="bold")
ax.annotate("", xy=(xk - 0.6, -140), xytext=(xc + 0.6, -140), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.6))
kaydet(fig, __file__)
