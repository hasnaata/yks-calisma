import sys; sys.path.insert(0, "tools")
from cizim import *

# Alıştırma soru 8: üç olayın önce/sonra tanecik modeli
# I: 4 XY -> 2 X2 + 2 Y2 (kimyasal)   II: 4 X2 düzenli -> 4 X2 dağınık (fiziksel)   III: 4 X2 + 2 Y2 -> 4 X2Y (kimyasal)
fig, axs = plt.subplots(3, 2, figsize=(5.6, 7.4))
RX, RY = 0.16, 0.24

def X(ax, x, y): ax.add_patch(patches.Circle((x, y), RX, facecolor=MAVI, edgecolor=MAVI, lw=1.2, zorder=5))
def Y(ax, x, y): ax.add_patch(patches.Circle((x, y), RY, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.5, zorder=4))
def iki(ax, f, x, y, a, d):
    t = np.radians(a)
    for s in (-1, 1): f(ax, x + s * d * np.cos(t), y + s * d * np.sin(t))
def xy(ax, x, y, a):
    t = np.radians(a); Y(ax, x - 0.14 * np.cos(t), y - 0.14 * np.sin(t)); X(ax, x + 0.22 * np.cos(t), y + 0.22 * np.sin(t))
def x2y(ax, x, y, a):
    Y(ax, x, y)
    for d in (a + 35, a + 145):
        t = np.radians(d); X(ax, x + 0.36 * np.cos(t), y + 0.36 * np.sin(t))
def kutu(ax, ust=""):
    ax.set_xlim(0, 3.2); ax.set_ylim(0, 2.8); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(patches.FancyBboxPatch((0.05, 0.05), 3.1, 2.25, boxstyle="round,pad=0.02,rounding_size=0.12", facecolor="none", edgecolor=SOLUK, lw=1.1))
    if ust: ax.text(1.6, 2.5, ust, ha="center", fontsize=12, color=SOLUK)

# I
a, b = axs[0]; kutu(a, "Önce"); kutu(b, "Sonra")
for (x, y, t) in [(0.7, 0.6, 0), (2.3, 0.7, 120), (0.9, 1.7, 230), (2.4, 1.75, 40)]: xy(a, x, y, t)
for (x, y, t) in [(0.75, 0.65, 30), (2.2, 1.7, 100)]: iki(b, X, x, y, t, 0.15)
for (x, y, t) in [(2.3, 0.6, 0), (0.9, 1.7, 70)]: iki(b, Y, x, y, t, 0.2)
# II
a, b = axs[1]; kutu(a); kutu(b)
for (x, y) in [(1.2, 0.55), (2.0, 0.55), (1.2, 1.0), (2.0, 1.0)]: iki(a, X, x, y, 0, 0.15)
for (x, y, t) in [(0.6, 0.6, 40), (2.6, 0.5, 100), (0.8, 1.85, 150), (2.4, 1.8, 10)]: iki(b, X, x, y, t, 0.15)
# III
a, b = axs[2]; kutu(a); kutu(b)
for (x, y, t) in [(0.55, 0.55, 20), (1.6, 0.5, 90), (2.65, 0.6, 150), (0.6, 1.8, 60)]: iki(a, X, x, y, t, 0.15)
for (x, y, t) in [(1.6, 1.75, 0), (2.6, 1.7, 120)]: iki(a, Y, x, y, t, 0.2)
for (x, y, t) in [(0.8, 0.55, 0), (2.4, 0.75, 180), (0.8, 1.75, 180), (2.35, 1.55, 0)]: x2y(b, x, y, t)

fig.tight_layout(h_pad=0.4, w_pad=3.0)
for i, ad in enumerate(("I.", "II.", "III.")):
    p0, p1 = axs[i, 0].get_position(), axs[i, 1].get_position()
    ym = p0.y0 + p0.height * 0.42
    fig.patches.append(patches.FancyArrowPatch((p0.x1 - 0.005, ym), (p1.x0 + 0.005, ym), transform=fig.transFigure,
                                               arrowstyle="-|>", mutation_scale=16, color=YAZI, lw=1.8))
    fig.text(p0.x0 - 0.02, ym, ad, ha="right", va="center", fontsize=14, fontweight="bold")
# Gösterim
fig.text(0.3, 0.0, "●", color=MAVI, fontsize=14, ha="center", va="center")
fig.text(0.33, 0.0, "X atomu", fontsize=12, va="center")
fig.text(0.58, 0.0, "●", color=SARI, fontsize=18, ha="center", va="center")
fig.text(0.61, 0.0, "Y atomu", fontsize=12, va="center")
kaydet(fig, __file__)
