import sys; sys.path.insert(0, "tools")
from cizim import *
from matplotlib.patches import Rectangle

# Termosun kesiti: çift duvar, arada vakum, iç yüzeyler gümüş kaplı, yalıtkan tıpa.
fig, ax = sekil(6.0, 4.2)
ax.axis("off"); ax.set_aspect("equal")
ax.set_xlim(-0.5, 11.0); ax.set_ylim(-0.5, 7.6)
# dış kap, vakum aralığı, iç kap
ax.add_patch(Rectangle((0, 0), 4.6, 6.2, facecolor="#ece8df", edgecolor=YAZI, lw=2))
ax.add_patch(Rectangle((0.45, 0.45), 3.7, 5.75, facecolor="white", edgecolor="#9aa0a8", lw=3))
ax.add_patch(Rectangle((0.8, 0.8), 3.0, 5.4, facecolor=KIRMIZI_ACIK, edgecolor="#9aa0a8", lw=3))
ax.add_patch(Rectangle((0.8, 0.8), 3.0, 4.2, facecolor="#f3c9bd", edgecolor="none"))
ax.text(2.3, 2.6, "sıcak\nsıvı", ha="center", va="center", fontsize=12, color=KIRMIZI)
ax.add_patch(Rectangle((1.0, 5.6), 2.6, 1.5, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.5))
def etiket(x, y, xt, yt, s, r):
    ax.plot([x, xt - 0.15], [y, yt], color=SOLUK, lw=1)
    ax.plot(x, y, "o", color=SOLUK, markersize=4)
    ax.text(xt, yt, s, va="center", fontsize=10.5, color=r)
etiket(3.6, 6.6, 5.4, 6.9, "Yalıtkan tıpa: üstten\niletim ve konveksiyonu azaltır", SARI)
etiket(3.98, 3.8, 5.4, 4.7, "Vakum: madde yok,\niletim ve konveksiyon olmaz", MAVI)
etiket(3.8, 2.0, 5.4, 2.5, "Gümüş kaplı yüzeyler:\nışımayı yansıtır", SOLUK)
etiket(4.6, 0.6, 5.4, 0.6, "Dış kap", YAZI)
kaydet(fig, __file__)
