import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı tuğlalar aynı zeminde sabit hızla çekiliyor: I geniş yüz, II dar yüz, III üst üste iki tuğla.
def ok(p, q, renk, lw=2.2):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, mutation_scale=14), zorder=6)
def tugla(x, y, w, h):
    ax.add_patch(patches.Rectangle((x, y), w, h, facecolor=KIRMIZI_ACIK, edgecolor=KIRMIZI, lw=1.6))
def dinamometre(x, y, ad):
    ax.plot([x, x + 0.5], [y, y], color=SOLUK, lw=1.4)
    ax.add_patch(patches.Rectangle((x + 0.5, y - 0.18), 1.2, 0.36, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.4))
    ax.text(x + 1.1, y + 0.32, ad, ha="center", color=MAVI, fontsize=12)
    ok((x + 1.7, y), (x + 2.4, y), MAVI)
fig, ax = sekil(6.2, 2.8)
ax.set_aspect("equal"); ax.axis("off")
xs = (-6.4, -1.6, 3.2)
for x0, ad in zip(xs, ("I", "II", "III")):
    ax.plot([x0 - 0.2, x0 + 4.2], [0, 0], color=SOLUK, lw=1.4)
    ax.text(x0 + 2.0, -0.55, ad, ha="center", fontsize=13, weight="bold")
tugla(-6.3, 0, 1.8, 0.6); dinamometre(-4.5, 0.3, "F₁")
tugla(-1.2, 0, 0.6, 1.8); dinamometre(-0.6, 0.3, "F₂")
tugla(3.3, 0, 1.8, 0.6); tugla(3.3, 0.6, 1.8, 0.6); dinamometre(5.1, 0.3, "F₃")
ax.set_xlim(-6.6, 7.8); ax.set_ylim(-0.9, 2.0)
kaydet(fig, __file__)
