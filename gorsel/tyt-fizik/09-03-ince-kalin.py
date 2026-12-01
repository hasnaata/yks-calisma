import sys; sys.path.insert(0, "tools")
from cizim import *

# İnce yaydan kalın yaya geçiş. Ölçekli: v_ince = 2·v_kalın, gelen genişlik 4, genlik 1,5.
# Empedans oranı 2: yansıyan genlik −0,5 (ters), iletilen genlik 1,0. İletilen genişlik 2.
def tepe(x, a, b, A):
    return np.where((x > a) & (x < b), A * np.sin(np.pi * (x - a) / (b - a)), 0)

def yay(ax, y0, atmalar):
    xs = np.linspace(-9, 0, 500); xk = np.linspace(0, 7, 400)
    ys = sum(tepe(xs, *p) for p in atmalar); yk = sum(tepe(xk, *p) for p in atmalar)
    ax.plot(xs, y0 + ys, color=MAVI, lw=1.6)
    ax.plot(xk, y0 + yk, color=MAVI, lw=4.2, solid_capstyle="butt")
    ax.plot(0, y0, "o", color=YAZI, ms=6, zorder=5)
    ax.text(0.1, y0 - 0.45, "O", fontsize=12)

def ok(ax, xm, y, yon, ad):
    ax.annotate("", xy=(xm + yon * 0.8, y), xytext=(xm - yon * 0.8, y), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.5))
    ax.text(xm, y + 0.12, ad, ha="center", va="bottom", fontsize=11, style="italic")

fig, ax = sekil(6.4, 4.6); ax.set_aspect("equal"); ax.axis("off")
# önce
y1 = 3.6
yay(ax, y1, [(-7, -3, 1.5)])
ok(ax, -5, y1 + 1.85, 1, "v")
ax.text(-5, y1 + 0.55, "gelen", ha="center", fontsize=11, color=SOLUK)
ax.text(-8, y1 - 0.6, "ince yay", fontsize=11, color=SOLUK); ax.text(4.5, y1 - 0.6, "kalın yay", fontsize=11, color=SOLUK)
ax.text(-11.5, y1, "Önce", fontsize=12, fontweight="bold", va="center")
# sonra
y2 = 0
yay(ax, y2, [(-6, -2, -0.5), (1, 3, 1.0)])
ok(ax, -4, y2 - 1.15, -1, "v")
ok(ax, 2, y2 + 1.4, 1, "v / 2")
ax.text(-4, y2 + 0.2, "yansıyan (çukur)", ha="center", fontsize=11, color=KIRMIZI)
ax.text(4.7, y2 + 0.45, "iletilen\n(tepe)", ha="center", fontsize=11, color=YESIL)
ax.text(-11.5, y2, "Sonra", fontsize=12, fontweight="bold", va="center")
ax.set_xlim(-11.7, 7.3); ax.set_ylim(-1.7, 6.0)
kaydet(fig, __file__)
