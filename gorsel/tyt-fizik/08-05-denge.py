import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı sıvıda üç denge durumu: yüzme, askıda kalma, batma. Ok uzunlukları kuvvetlerle orantılı.
fig, ax = sekil(6.4, 3.8)
ax.set_aspect("equal"); ax.axis("off")
W, H, ara = 3.0, 3.0, 3.6
def kap(x):
    ax.add_patch(patches.Rectangle((x, 0), W, H, facecolor=MAVI_ACIK, edgecolor="none"))
    ax.plot([x, x, x + W, x + W], [H + 0.9, 0, 0, H + 0.9], color=YAZI, lw=2)
    ax.plot([x, x + W], [H, H], color=MAVI, lw=1.2)
def ok(x, y0, y1, renk, ad, ety):
    ax.annotate("", xy=(x, y1), xytext=(x, y0), arrowprops=dict(arrowstyle="-|>", color=renk, lw=2), zorder=6)
    ax.text(x + 0.12, ety, ad, color=renk, fontsize=12, ha="left", va="center", zorder=6)
s = 0.8  # kutu kenarı
def durum(x, yc, renk, ad, oz, G, F, N=0):
    kap(x); cx = x + W / 2
    ax.add_patch(patches.Rectangle((cx - s / 2, yc - s / 2), s, s, facecolor=renk, edgecolor=YAZI, lw=1.4, zorder=4))
    ok(cx, yc, yc + F, YESIL, "$F_K$", yc + s / 2 + (F - s / 2) / 2)
    ok(cx, yc, yc - G, KIRMIZI, "$G$", yc - s / 2 - (G - s / 2) / 2 - 0.05)
    if N: ok(cx + 0.65, 0, N, SARI, "$N$", N / 2 + 0.05)
    ax.text(cx, -1.05, ad, ha="center", va="top", fontsize=12)
    ax.text(cx, -1.6, oz, ha="center", va="top", fontsize=12, color=MAVI)
durum(0, H, "#e9c46a", "Yüzme", r"$d_{cisim} < d_{sıvı}$", 1.0, 1.0)
durum(ara, 1.6, "#a8c5a0", "Askıda kalma", r"$d_{cisim} = d_{sıvı}$", 1.0, 1.0)
durum(2 * ara, s / 2, "#8f959e", "Batma", r"$d_{cisim} > d_{sıvı}$", 1.3, 0.8, N=0.5)
ax.set_xlim(-0.3, 2 * ara + W + 0.3); ax.set_ylim(-2.2, H + 1.2)
kaydet(fig, __file__)
