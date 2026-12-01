import sys; sys.path.insert(0, "tools")
from cizim import *

def kure(ax, x, y, isaret, r=0.42):
    renk = {"+": KIRMIZI, "−": MAVI, "": SOLUK}[isaret]
    dolgu = {"+": KIRMIZI_ACIK, "−": MAVI_ACIK, "": "white"}[isaret]
    ax.add_patch(patches.Circle((x, y), r, facecolor=dolgu, edgecolor=renk, lw=2))
    ax.text(x, y, isaret if isaret else "nötr", ha="center", va="center", color=renk,
            fontsize=22 if isaret else 11, fontweight="bold")

def ok(ax, x1, x2, y):
    ax.annotate("", xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.8, mutation_scale=16))

fig, ax = sekil(6.0, 4.6)
ax.axis("off"); ax.set_aspect("equal")
satirlar = [("−", "−", "İter", True), ("+", "+", "İter", True), ("+", "−", "Çeker", False), ("+", "", "Çeker", False), ("", "", "Etki yok", None)]
for i, (a, b, yazi, iter_) in enumerate(satirlar):
    y = -i * 1.15
    kure(ax, 1.6, y, a); kure(ax, 3.8, y, b)
    if iter_ is True:
        ok(ax, 1.1, 0.4, y); ok(ax, 4.3, 5.0, y)
    elif iter_ is False:
        ok(ax, 2.1, 2.55, y); ok(ax, 3.3, 2.85, y)
    ax.text(5.5, y, yazi, va="center", fontsize=13, color=YAZI if iter_ is not None else SOLUK, fontweight="bold")
ax.set_xlim(0.2, 7.2); ax.set_ylim(-5.2, 0.6)
kaydet(fig, __file__)
