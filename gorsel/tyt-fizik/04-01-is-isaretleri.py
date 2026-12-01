import sys; sys.path.insert(0, "tools")
from cizim import *

# Sağa kayan kutuya etki eden üç kuvvet: F1 hareket yönünde (+ iş), F2 zıt yönde (− iş), F3 dik (iş yok).
def ok(p, q, renk, lw=2.6):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=lw, mutation_scale=18), zorder=6)
fig, ax = sekil(6, 4.2)
ax.set_aspect("equal"); ax.axis("off")
ax.plot([-4, 4.2], [0, 0], color=SOLUK, lw=1.6)
for x in np.arange(-3.9, 4.2, 0.35):
    ax.plot([x, x - 0.25], [0, -0.25], color=CIZGI, lw=1)
ax.add_patch(patches.Rectangle((-1, 0), 2, 1.4, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.8, zorder=3))
ok((1, 0.7), (2.9, 0.7), MAVI); ax.text(3.0, 0.95, "F₁", color=MAVI, fontsize=15, weight="bold")
ax.text(3.0, 0.25, "iş > 0", color=MAVI, fontsize=12)
ok((-1, 0.7), (-2.6, 0.7), KIRMIZI); ax.text(-2.7, 0.95, "F₂", color=KIRMIZI, fontsize=15, weight="bold", ha="right")
ax.text(-2.7, 0.25, "iş < 0", color=KIRMIZI, fontsize=12, ha="right")
ok((0, 1.4), (0, 2.9), YESIL); ax.text(0.2, 2.55, "F₃", color=YESIL, fontsize=15, weight="bold")
ax.text(0.2, 2.05, "iş = 0", color=YESIL, fontsize=12)
ax.annotate("", xy=(3.4, 3.4), xytext=(1.4, 3.4), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.6, mutation_scale=14))
ax.text(2.4, 3.6, "hareket yönü", ha="center", color=SOLUK, fontsize=12)
ax.annotate("", xy=(3.2, -0.75), xytext=(-1, -0.75), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.3))
ax.text(1.1, -1.15, "Δx", ha="center", color=YAZI, fontsize=13)
ax.set_xlim(-4.2, 4.4); ax.set_ylim(-1.5, 4.0)
kaydet(fig, __file__)
