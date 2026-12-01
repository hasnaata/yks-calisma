import sys; sys.path.insert(0, "tools")
from cizim import *

# Aynı yönlü (tepe + tepe) atmaların üst üste binmesi. Ölçekli: A_K = 2, A_L = 1, genişlikler 2 birim.
def tepe(x, a, b, A):
    return np.where((x > a) & (x < b), A * np.sin(np.pi * (x - a) / (b - a)), 0)

def ok(ax, xm, y, yon, ad="v"):
    ax.annotate("", xy=(xm + yon * 0.7, y), xytext=(xm - yon * 0.7, y), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.4))
    ax.text(xm, y + 0.1, ad, ha="center", va="bottom", fontsize=11, style="italic")

def genlik(ax, xt, y0, A, ad, renk, x=None):
    # ok, tepenin sağında; tepeden oka noktalı çizgi
    x = xt + 1.4
    ax.plot([xt, x + 0.15], [y0 + A, y0 + A], color=renk, lw=1, ls=":")
    ax.annotate("", xy=(x, y0 + A), xytext=(x, y0), arrowprops=dict(arrowstyle="<->", color=renk, lw=1.3, shrinkA=0, shrinkB=0))
    ax.text(x + 0.2, y0 + A / 2, ad, va="center", fontsize=11, color=renk)

fig, ax = sekil(6.0, 5.6); ax.set_aspect("equal"); ax.axis("off")
x = np.linspace(-7, 7, 700)
satir = [(6.6, "Önce", [(-5, -3, 2), (3, 5, 1)]), (2.8, "Üst üste", [(-1, 1, 3)]), (0, "Sonra", [(3, 5, 2), (-5, -3, 1)])]
for y0, ad, at in satir:
    ax.plot(x, y0 + sum(tepe(x, *p) for p in at), color=MAVI, lw=2.2)
    ax.text(-9.4, y0 + 0.1, ad, fontsize=12, fontweight="bold", va="bottom")
# önce
y0 = 6.6
ax.text(-4, y0 - 0.5, "K", ha="center", fontsize=12, color=MAVI); ax.text(4, y0 - 0.5, "L", ha="center", fontsize=12, color=MAVI)
genlik(ax, -4, y0, 2, "A$_K$", YESIL); genlik(ax, 4, y0, 1, "A$_L$", SARI)
ok(ax, -4, y0 + 2.3, 1); ok(ax, 4, y0 + 1.3, -1)
# üst üste
y0 = 2.8
genlik(ax, 0, y0, 3, "A = A$_K$ + A$_L$", MAVI)
ax.text(0, y0 - 0.5, "K + L", ha="center", fontsize=12, color=MAVI)
# sonra
y0 = 0
ax.text(4, y0 - 0.5, "K", ha="center", fontsize=12, color=MAVI); ax.text(-4, y0 - 0.5, "L", ha="center", fontsize=12, color=MAVI)
ok(ax, 4, y0 + 2.3, 1); ok(ax, -4, y0 + 1.3, -1)
ax.set_xlim(-9.5, 7.2); ax.set_ylim(-0.9, 9.4)
kaydet(fig, __file__)
