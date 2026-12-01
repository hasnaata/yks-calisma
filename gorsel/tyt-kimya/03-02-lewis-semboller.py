import sys; sys.path.insert(0, "tools")
from cizim import *

# 1. ve 2. periyot elementlerinin Lewis (nokta) sembolleri. Noktalar önce sağ, sol, üst, alt tek tek; sonra çiftlenir.
SIRA = ("sag", "sol", "ust", "alt")

def lewis(ax, x, y, s, n, cift_he=False, renk=MAVI):
    ax.text(x, y, s, ha="center", va="center", fontsize=22, fontweight="bold", color=YAZI)
    w = 0.36 + 0.28 * (len(s) - 1)
    yer = {"sag": (x + w, y, "d"), "sol": (x - w, y, "d"), "ust": (x, y + 0.42, "y"), "alt": (x, y - 0.40, "y")}
    say = dict.fromkeys(SIRA, 0)
    if cift_he: say["sag"] = 2
    else:
        for i in range(n):
            say[SIRA[i % 4] if i < 4 else SIRA[(i - 4) % 4]] += 1
    for k, m in say.items():
        px, py, yon = yer[k]
        ofs = [0] if m == 1 else ([-0.09, 0.09] if m == 2 else [])
        for o in ofs:
            ax.add_patch(patches.Circle((px, py + o) if yon == "d" else (px + o, py), 0.045, color=renk, zorder=5))

fig, ax = sekil(6.2, 3.9)
ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.75, 5.4); ax.set_aspect("equal"); ax.axis("off")
ogeler = [("H", 1, "1"), ("He", 2, "2"), ("Li", 3, "2) 1"), ("Be", 4, "2) 2"), ("B", 5, "2) 3"),
          ("C", 6, "2) 4"), ("N", 7, "2) 5"), ("O", 8, "2) 6"), ("F", 9, "2) 7"), ("Ne", 10, "2) 8")]
for i, (s, z, diz) in enumerate(ogeler):
    x = 1.0 + 2.0 * (i % 5); y = 4.0 if i < 5 else 1.0
    deg = int(diz.split()[-1])
    lewis(ax, x, y, s, deg, cift_he=(s == "He"))
    ax.text(x, y - 0.9, f"Z = {z}", ha="center", va="center", fontsize=11, color=SOLUK)
    ax.text(x, y - 1.35, diz, ha="center", va="center", fontsize=11, color=MAVI)
kaydet(fig, __file__)
