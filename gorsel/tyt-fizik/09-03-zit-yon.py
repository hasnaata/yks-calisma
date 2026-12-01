import sys; sys.path.insert(0, "tools")
from cizim import *

# Zıt yönlü (tepe + çukur) atmalar. Sol: A_K = 2, A_L = 1 → üst üstede 1 birim tepe.
# Sağ: genlik ve genişlikleri eşit (1,5) → üst üstede yay bir an düz.
def tepe(x, a, b, A):
    return np.where((x > a) & (x < b), A * np.sin(np.pi * (x - a) / (b - a)), 0)

def ok(ax, xm, y, yon):
    ax.annotate("", xy=(xm + yon * 0.6, y), xytext=(xm - yon * 0.6, y), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.4))
    ax.text(xm, y + 0.1, "v", ha="center", va="bottom", fontsize=11, style="italic")

fig, ax = sekil(6.4, 4.6); ax.set_aspect("equal"); ax.axis("off")
for dx, AK, AL in ((0, 2, 1), (11, 1.5, 1.5)):
    x = np.linspace(-4.5, 4.5, 500)
    on = tepe(x, -3.5, -1.5, AK) + tepe(x, 1.5, 3.5, -AL)
    ust = tepe(x, -1, 1, AK) + tepe(x, -1, 1, -AL)
    y1, y2 = 4.4, 0
    ax.plot(x + dx, y1 + on, color=MAVI, lw=2.2); ax.plot(x + dx, y2 + ust, color=MAVI, lw=2.2)
    ax.text(dx - 2.5, y1 - 0.55, "K", ha="center", fontsize=12, color=MAVI)
    ax.text(dx + 2.5, y1 + 0.25, "L", ha="center", fontsize=12, color=MAVI)
    ok(ax, dx - 1.0, y1 + AK + 0.1, 1); ok(ax, dx + 2.5, y1 - AL - 1.05, -1)
y2 = 0
ax.plot([0, 1.55], [1, 1], color=YESIL, lw=1, ls=":")
ax.annotate("", xy=(1.4, 1), xytext=(1.4, 0), arrowprops=dict(arrowstyle="<->", color=YESIL, lw=1.3, shrinkA=0, shrinkB=0))
ax.text(1.65, 0.5, "A$_K$ − A$_L$", va="center", fontsize=11, color=YESIL)
ax.text(0, -0.5, "K + L", ha="center", fontsize=12, color=MAVI)
ax.add_patch(patches.Circle((11, 0), 1.3, fill=False, ls="--", color=SOLUK, lw=1))
ax.text(11, -1.85, "K + L: yay bir an düz", ha="center", fontsize=11, color=KIRMIZI)
ax.text(0, 7.4, "Genlikler farklı", ha="center", fontsize=12, fontweight="bold")
ax.text(11, 7.4, "Simetrik atmalar", ha="center", fontsize=12, fontweight="bold")
ax.text(-6.9, 4.4, "Önce", fontsize=11.5, fontweight="bold", va="center")
ax.text(-6.9, 0, "Üst\nüste", fontsize=11.5, fontweight="bold", va="center")
ax.set_xlim(-7.0, 15.7); ax.set_ylim(-2.3, 7.9)
kaydet(fig, __file__)
