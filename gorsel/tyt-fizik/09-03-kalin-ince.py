import sys; sys.path.insert(0, "tools")
from cizim import *

# Kalın yaydan ince yaya geçiş. Ölçekli: v_ince = 2·v_kalın, gelen genişlik 2, genlik 1,5.
# Empedans oranı 1/2: yansıyan genlik +0,5 (düz), iletilen genlik 2,0. İletilen genişlik 4.
def tepe(x, a, b, A):
    return np.where((x > a) & (x < b), A * np.sin(np.pi * (x - a) / (b - a)), 0)

def yay(ax, y0, atmalar):
    xk = np.linspace(-7, 0, 400); xs = np.linspace(0, 9, 500)
    yk = sum(tepe(xk, *p) for p in atmalar); ys = sum(tepe(xs, *p) for p in atmalar)
    ax.plot(xk, y0 + yk, color=MAVI, lw=4.2, solid_capstyle="butt")
    ax.plot(xs, y0 + ys, color=MAVI, lw=1.6)
    ax.plot(0, y0, "o", color=YAZI, ms=6, zorder=5)
    ax.text(-0.45, y0 + 0.2, "O", fontsize=12)

def ok(ax, xm, y, yon, ad):
    ax.annotate("", xy=(xm + yon * 0.8, y), xytext=(xm - yon * 0.8, y), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.5))
    ax.text(xm, y + 0.12, ad, ha="center", va="bottom", fontsize=11, style="italic")

fig, ax = sekil(6.4, 4.8); ax.set_aspect("equal"); ax.axis("off")
y1 = 4.0
yay(ax, y1, [(-5, -3, 1.5)])
ok(ax, -4, y1 + 1.85, 1, "v")
ax.text(-2.2, y1 + 0.75, "gelen", ha="center", fontsize=11, color=SOLUK)
ax.text(-7, y1 - 0.65, "kalın yay", fontsize=11, color=SOLUK); ax.text(6.5, y1 - 0.65, "ince yay", fontsize=11, color=SOLUK)
ax.text(-9.5, y1, "Önce", fontsize=12, fontweight="bold", va="center")
# sonra: gelen arka ucu O'ya vardıktan τ = 1 s sonra (v_kalın = 1)
y2 = 0
yay(ax, y2, [(-3, -1, 0.5), (2, 6, 2.0)])
ok(ax, -2, y2 + 0.85, -1, "v")
ok(ax, 4, y2 + 2.35, 1, "2v")
ax.text(-3.2, y2 - 0.6, "yansıyan (tepe)", ha="center", fontsize=11, color=KIRMIZI)
ax.text(4, y2 - 0.6, "iletilen (tepe)", ha="center", fontsize=11, color=YESIL)
ax.text(-9.5, y2, "Sonra", fontsize=12, fontweight="bold", va="center")
ax.set_xlim(-9.7, 9.3); ax.set_ylim(-1.1, 6.4)
kaydet(fig, __file__)
