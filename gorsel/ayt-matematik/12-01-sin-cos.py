import sys; sys.path.insert(0, "tools")
from cizim import *

def P(x, y): return np.array([x, y], float)
def kutup(d, r=1.0): return P(r * np.cos(np.radians(d)), r * np.sin(np.radians(d)))
def cember(ax):
    ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), color=YAZI, lw=2, zorder=2)
    ok = dict(arrowstyle="-|>", color=SOLUK, lw=1.3, mutation_scale=12)
    ax.annotate("", xy=(1.4, 0), xytext=(-1.4, 0), arrowprops=ok)
    ax.annotate("", xy=(0, 1.4), xytext=(0, -1.4), arrowprops=ok)
    ax.text(1.4, -0.08, "x", ha="center", va="top", color=SOLUK, fontsize=11)
    ax.text(0.07, 1.4, "y", ha="left", va="center", color=SOLUK, fontsize=11)
    ax.set_xlim(-1.5, 1.6); ax.set_ylim(-1.75, 1.5)
def yay(ax, a1, a2, r, ad, renk, k=1.45):
    ax.add_patch(patches.Arc((0, 0), 2 * r, 2 * r, theta1=min(a1, a2), theta2=max(a1, a2), color=renk, lw=1.6))
    m = np.radians((a1 + a2) / 2)
    ax.text(k * r * np.cos(m), k * r * np.sin(m), ad, ha="center", va="center", color=renk, fontsize=12)

# Ders: sin x = 1/2 -> y = 1/2 doğrusu çemberi θ = 30° ve π − θ = 150° noktalarında keser.
#       cos x = 1/2 -> x = 1/2 doğrusu çemberi θ = 60° ve −θ = −60° noktalarında keser.
fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.6))
ax = axs[0]; cember(ax)
ax.plot([-1.35, 1.35], [0.5, 0.5], color=KIRMIZI, lw=1.4, zorder=1)
ax.text(1.38, 0.5, "y = a", color=KIRMIZI, fontsize=11, ha="left", va="center"); ax.set_xlim(-1.5, 2.0)
for d, r in ((30, MAVI), (150, YESIL)):
    q = kutup(d); ax.plot([0, q[0]], [0, q[1]], color=r, lw=1.8); ax.plot(*q, "o", color=r, markersize=6, zorder=5)
yay(ax, 0, 30, 0.32, "θ", MAVI, k=1.5)
yay(ax, 0, 150, 0.18, "", YESIL)
ax.text(-0.42, 0.86, "π − θ", color=YESIL, fontsize=12, ha="right", va="center")
ax.text(0.05, -1.55, "sin x = a", fontsize=12, ha="center", va="top")
ax = axs[1]; cember(ax)
ax.plot([0.5, 0.5], [-1.35, 1.35], color=KIRMIZI, lw=1.4, zorder=1)
ax.text(0.56, 1.32, "x = a", color=KIRMIZI, fontsize=11, ha="left", va="top")
for d, r in ((60, MAVI), (-60, YESIL)):
    q = kutup(d); ax.plot([0, q[0]], [0, q[1]], color=r, lw=1.8); ax.plot(*q, "o", color=r, markersize=6, zorder=5)
yay(ax, 0, 60, 0.3, "θ", MAVI, k=1.55)
yay(ax, -60, 0, 0.3, "−θ", YESIL, k=1.7)
ax.text(0.05, -1.55, "cos x = a", fontsize=12, ha="center", va="top")
fig.subplots_adjust(wspace=0.05)
kaydet(fig, __file__)
