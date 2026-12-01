import sys; sys.path.insert(0, "tools")
from cizim import *

# Sarı cisim: beyaz ışıkta kırmızı ve yeşili yansıtır (sarı görünür); mavi ışıkta hiçbir şey yansıtmaz (siyah görünür).
K, Y, M, S = "#e02424", "#16a34a", "#2563eb", "#f5c400"
fig, ax = sekil(6.4, 3.3)

def isin(x0, y0, x1, y1, renk):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=renk, lw=2, mutation_scale=13))

def panel(x0, gelen, yansiyan, baslik, sonuc, yuzey):
    ax.add_patch(patches.Rectangle((x0 + 0.3, 0), 4.6, 0.45, fc=yuzey, ec=SOLUK, lw=1.2))
    ax.text(x0 + 2.6, 0.22, "sarı cisim", ha="center", va="center", fontsize=11, color=YAZI if yuzey == S else "white")
    for i, r in enumerate(gelen):
        d = (i - (len(gelen) - 1) / 2) * 0.22
        ax.plot([x0 + 0.7 + d, x0 + 2.45 + d], [3.1, 0.45], color=r, lw=2)
        isin(x0 + 0.7 + d, 3.1, x0 + 1.45 + d, 1.97, r)
    for i, r in enumerate(yansiyan):
        d = (i - (len(yansiyan) - 1) / 2) * 0.22
        ax.plot([x0 + 2.75 + d, x0 + 4.5 + d], [0.45, 3.1], color=r, lw=2)
        isin(x0 + 2.75 + d, 0.45, x0 + 3.9 + d, 2.19, r)
    ax.text(x0 + 2.6, 3.75, baslik, ha="center", fontsize=12, fontweight="bold")
    ax.text(x0 + 2.6, -0.45, sonuc, ha="center", va="top", fontsize=11)

panel(0, (K, Y, M), (K, Y), "beyaz ışık", "kırmızı ve yeşil yansır\ncisim sarı görünür", S)
panel(5.8, (M,), (), "mavi ışık", "mavi soğurulur, ışık yansımaz\ncisim siyah görünür", "#1d1f24")
ax.plot([5.45, 5.45], [-1.3, 3.9], color=CIZGI, lw=1)
ax.set_xlim(-0.1, 11.0); ax.set_ylim(-1.4, 4.1); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
