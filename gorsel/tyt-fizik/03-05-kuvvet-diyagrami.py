import sys; sys.path.insert(0, "tools")
from cizim import *

# Sürtünmeli yatay zeminde sağa kayan kutuya etki eden kuvvetler.
def ok(p, q, renk, lw=2.6):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, mutation_scale=18), zorder=6)
fig, ax = sekil(5.6, 4.6)
ax.set_aspect("equal"); ax.axis("off")
# zemin
ax.plot([-3.2, 3.4], [0, 0], color=SOLUK, lw=1.6)
for x in np.arange(-3.1, 3.4, 0.35):
    ax.plot([x, x - 0.25], [0, -0.25], color=CIZGI, lw=1)
ax.text(2.9, -0.65, "sürtünmeli zemin", ha="right", color=SOLUK, fontsize=11)
# kutu
ax.add_patch(patches.Rectangle((-1, 0), 2, 1.6, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.8, zorder=3))
ax.text(-0.6, 0.8, "m", ha="center", va="center", fontsize=15, color=SARI, zorder=7)
# kuvvetler
ok((1, 0.8), (2.9, 0.8), MAVI); ax.text(2.95, 1.05, "F", color=MAVI, fontsize=14, weight="bold")
ok((-1, 0.12), (-2.5, 0.12), KIRMIZI); ax.text(-2.55, 0.35, "Fs", color=KIRMIZI, fontsize=14, weight="bold", ha="right")
ok((0.25, 1.6), (0.25, 3.1), YESIL); ax.text(0.45, 2.9, "N (tepki)", color=YESIL, fontsize=13)
ok((-0.25, 0.8), (-0.25, -1.4), YAZI); ax.text(-0.45, -1.35, "G = m · g", color=YAZI, fontsize=13, ha="right")
# hareket yönü
ax.annotate("", xy=(1.0, 3.7), xytext=(-1.0, 3.7), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.6, mutation_scale=14))
ax.text(0, 3.95, "hareket yönü", ha="center", color=SOLUK, fontsize=12)
ax.set_xlim(-3.4, 3.8); ax.set_ylim(-1.7, 4.3)
kaydet(fig, __file__)
