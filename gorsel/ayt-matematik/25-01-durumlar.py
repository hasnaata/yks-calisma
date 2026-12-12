import sys; sys.path.insert(0, "tools")
from cizim import *
import matplotlib.pyplot as plt

# Aynı r = 1,5 çember; merkezden doğruya uzaklık h = 0,8 (kesen), 1,5 (teğet), 2,2 (kesmez).
fig, eks = plt.subplots(1, 3, figsize=(6.4, 3.0))
r = 1.5
basliklar = [("h < r", "iki noktada keser", 0.8), ("h = r", "teğet", 1.5), ("h > r", "kesmez", 2.2)]
for ax, (ust, alt, h) in zip(eks, basliklar):
    ax.axis("off"); ax.set_aspect("equal")
    ax.set_xlim(-2.1, 2.1); ax.set_ylim(-3.05, 1.9)
    ax.add_patch(patches.Circle((0, 0), r, fill=False, color=YAZI, lw=1.8))
    ax.plot(0, 0, "o", color=YAZI, ms=4); ax.text(0.1, 0.08, "O", fontsize=11)
    y = -h
    ax.annotate("", xy=(2.05, y), xytext=(-2.05, y), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.6))
    ax.plot([0, 0], [0, y], "--", color=KIRMIZI, lw=1.4)
    ax.add_patch(patches.Rectangle((0, y), 0.18, 0.18, fill=False, color=KIRMIZI, lw=1))
    ax.text(-0.3, y / 2, "h", color=KIRMIZI, fontsize=11, ha="center", va="center")
    ax.plot([0, -r * np.cos(np.radians(40))], [0, r * np.sin(np.radians(40))], color=YESIL, lw=1.6)
    ax.text(-0.75, 0.25, "r", color=YESIL, fontsize=11)
    if h < r:
        x = np.sqrt(r ** 2 - h ** 2)
        for s in (-1, 1): ax.plot(s * x, y, "o", color=MAVI, ms=5, zorder=5)
    elif h == r:
        ax.plot(0, y, "o", color=MAVI, ms=5, zorder=5)
    ax.text(0, 1.65, ust, ha="center", fontsize=12, fontweight="bold")
    ax.text(0, -2.95, alt, ha="center", fontsize=11, color=MAVI)
fig.subplots_adjust(wspace=0.05)
kaydet(fig, __file__)
