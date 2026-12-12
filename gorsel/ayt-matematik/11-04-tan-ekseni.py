import sys; sys.path.insert(0, "tools")
from cizim import *

def P(x, y): return np.array([x, y], float)
def kutup(derece, r=1.0): return P(r * np.cos(np.radians(derece)), r * np.sin(np.radians(derece)))

# Ders, bölüm 1: tan α = 1/2 iken tan 2α = 4/3 (2 tan α = 1 değil).
# Birim çember, tanjant ekseni x = 1; OP ve OQ ışınları ekseni (1, 1/2) ve (1, 4/3) noktalarında keser.
a = np.degrees(np.arctan(0.5)); b = 2 * a
fig, ax = sekil(5.6, 5.2)
ax.set_aspect("equal"); ax.axis("off")
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=YAZI, lw=2, zorder=2)
ok = dict(arrowstyle="-|>", color=SOLUK, lw=1.3, mutation_scale=12)
ax.annotate("", xy=(1.75, 0), xytext=(-1.2, 0), arrowprops=ok)
ax.annotate("", xy=(0, 1.65), xytext=(0, -1.2), arrowprops=ok)
ax.text(1.75, -0.07, "x", ha="center", va="top", color=SOLUK, fontsize=12)
ax.text(0.06, 1.65, "y", ha="left", va="center", color=SOLUK, fontsize=12)
ax.plot([1, 1], [-1.15, 1.6], color=KIRMIZI, lw=1.3, zorder=1)
ax.text(1.04, -1.12, "x = 1", color=KIRMIZI, fontsize=11, ha="left", va="bottom")
# ışınlar
ax.plot([0, 1], [0, 0.5], color=MAVI, lw=2, zorder=3)
ax.plot([0, 1], [0, 4 / 3], color=YESIL, lw=2, zorder=3)
# yaylar
ax.add_patch(patches.Arc((0, 0), 0.5, 0.5, theta1=0, theta2=a, color=MAVI, lw=1.6))
ax.text(0.33 * np.cos(np.radians(a / 2)), 0.33 * np.sin(np.radians(a / 2)), "α", color=MAVI, fontsize=13, ha="center", va="center")
ax.add_patch(patches.Arc((0, 0), 0.9, 0.9, theta1=0, theta2=b, color=YESIL, lw=1.6))
ax.text(0.58 * np.cos(np.radians(b * 0.62)), 0.58 * np.sin(np.radians(b * 0.62)), "2α", color=YESIL, fontsize=13, ha="center", va="center")
for y, r in ((0.5, MAVI), (4 / 3, YESIL), (0, YAZI)):
    ax.plot(1, y, "o", color=r, markersize=7, zorder=5)
ax.plot(1, 1, "o", color=KIRMIZI, markersize=7, markerfacecolor="white", zorder=5)
ax.text(1.08, 0.5, "tan α = 1/2", color=MAVI, fontsize=12, ha="left", va="center")
ax.text(1.08, 4 / 3, "tan 2α = 4/3", color=YESIL, fontsize=12, ha="left", va="center")
ax.text(1.08, 1.0, "2·tan α = 1 (yanlış)", color=KIRMIZI, fontsize=11, ha="left", va="center")
ax.text(-0.05, -0.05, "O", ha="right", va="top", fontsize=12)
ax.text(1.05, -0.05, "A", ha="left", va="top", fontsize=12)
ax.set_xlim(-1.25, 2.75); ax.set_ylim(-1.25, 1.7)
kaydet(fig, __file__)
