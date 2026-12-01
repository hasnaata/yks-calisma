import sys; sys.path.insert(0, "tools")
from cizim import *

# A (küçük kütle) ve B (büyük kütle) birbirini eşit büyüklükte, zıt yönlü kuvvetlerle çeker. Oklar eşit uzunlukta.
fig, ax = sekil(6, 3.2)
ax.set_aspect("equal"); ax.axis("off")
A, B = (0, 0), (7, 0)
ax.add_patch(patches.Circle(A, 0.8, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
ax.add_patch(patches.Circle(B, 1.5, facecolor=SARI_ACIK, edgecolor=SARI, lw=2))
for p in (A, B): ax.plot(*p, "o", color=YAZI, markersize=5, zorder=5)
ax.text(0, 1.0, r"A  ($m_A$)", ha="center", va="bottom", fontsize=13, color=MAVI)
ax.text(7, 1.7, r"B  ($m_B$)", ha="center", va="bottom", fontsize=13, color=SARI)
def ok(p, q):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.6, mutation_scale=18), zorder=6)
ok((0, 0), (2.2, 0)); ax.text(1.1, 0.18, r"$F$", color=KIRMIZI, ha="center", va="bottom", fontsize=14)
ok((7, 0), (4.8, 0)); ax.text(5.9, 0.18, r"$F$", color=KIRMIZI, ha="center", va="bottom", fontsize=14)
ax.annotate("", xy=(7, -1.9), xytext=(0, -1.9), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.4))
for x in (0, 7): ax.plot([x, x], [-0.1, -2.05], color=SOLUK, lw=1, ls=":")
ax.text(3.5, -2.05, "d (merkezler arası uzaklık)", ha="center", va="top", fontsize=12, color=SOLUK)
ax.set_xlim(-1.2, 8.8); ax.set_ylim(-2.8, 2.4)
kaydet(fig, __file__)
