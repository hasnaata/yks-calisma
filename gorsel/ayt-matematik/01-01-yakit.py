import sys; sys.path.insert(0, "tools")
from cizim import *

# Depodaki yakıt: f(x) = 48 − 0,08x (x km). (0, 48), (200, 32), (600, 0).
fig, ax = sekil(5.8, 3.8)
eksenler(ax, x=(0, 720), y=(0, 56))
ax.set_xticks([100, 200, 300, 400, 500, 600]); ax.set_xticklabels(["", "200", "", "", "", "600"])
ax.set_yticks([8, 16, 24, 32, 40, 48]); ax.set_yticklabels(["", "", "", "32", "", "48"])
ax.plot([0, 600], [48, 0], color=MAVI)
ax.plot([200, 200], [0, 32], ":", color=SOLUK, lw=1.2); ax.plot([0, 200], [32, 32], ":", color=SOLUK, lw=1.2)
nokta(ax, 0, 48, renk=MAVI); nokta(ax, 200, 32, renk=MAVI); nokta(ax, 600, 0, renk=KIRMIZI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(215, 34, "(200, 32)", color=MAVI, fontsize=12, bbox=kutu)
ax.text(565, 10, "depo boş", color=KIRMIZI, fontsize=12, ha="left", bbox=kutu)
ax.text(718, 3.5, "yol (km)", ha="right", fontsize=12, color=SOLUK)
ax.text(12, 53, "yakıt (L)", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
