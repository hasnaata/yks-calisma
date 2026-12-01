import sys; sys.path.insert(0, "tools")
from cizim import *

# Periyodik sistemin ilk 4 periyodu; harfler gerçek sembol değildir.
fig, ax = sekil(6.4, 2.9)
ax.set_xlim(-0.8, 18.1); ax.set_ylim(-4.2, 1.1); ax.set_aspect("equal"); ax.axis("off")
harfler = {(1, 1): "X", (3, 2): "Y", (3, 14): "Z", (2, 17): "T", (3, 18): "Q"}
for p in range(1, 5):
    if p == 1: ss = [1, 18]
    elif p <= 3: ss = [1, 2] + list(range(13, 19))
    else: ss = list(range(1, 19))
    for s in ss:
        h = harfler.get((p, s))
        ax.add_patch(patches.Rectangle((s - 1, -p), 0.94, 0.94, facecolor=MAVI_ACIK if h else "white",
                                       edgecolor=MAVI if h else SOLUK, lw=1.0 if h else 0.6))
        if h: ax.text(s - 0.53, -p + 0.45, h, ha="center", va="center", fontsize=12, fontweight="bold", color=YAZI)
for p in range(1, 5):
    ax.text(-0.4, -p + 0.47, str(p), ha="center", va="center", fontsize=10, color=SOLUK)
for s, h in {1: "1A", 2: "2A", 13: "3A", 14: "4A", 15: "5A", 16: "6A", 17: "7A", 18: "8A"}.items():
    y = 0.05 if s in (1, 18) else -0.95
    ax.text(s - 0.53, y, h, ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=SOLUK)
kaydet(fig, __file__)
