import sys; sys.path.insert(0, "tools")
from cizim import *

# Alıştırma Soru 9: X (H2O), Y (CO2), Z (N2) moleküllerinin Lewis yapıları. Ortaklanmamış çiftler tek renk.
def atom(ax, x, y, s, ciftler=()):
    ax.text(x, y, s, ha="center", va="center", fontsize=20, fontweight="bold", zorder=4)
    for aci_ in ciftler:
        a = np.radians(aci_); cx, cy = x + 0.42 * np.cos(a), y + 0.42 * np.sin(a)
        dx, dy = -np.sin(a) * 0.09, np.cos(a) * 0.09
        for sgn in (1, -1):
            ax.add_patch(patches.Circle((cx + sgn * dx, cy + sgn * dy), 0.045, color=MAVI, zorder=5))

def bag(ax, a, b, kat=1, kes=0.3):
    (x1, y1), (x2, y2) = a, b
    L = np.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    for o in np.linspace(-(kat - 1) * 0.07, (kat - 1) * 0.07, kat):
        ax.plot([x1 + ux * kes - uy * o, x2 - ux * kes - uy * o], [y1 + uy * kes + ux * o, y2 - uy * kes + ux * o], color=YAZI, lw=1.8, zorder=3)

fig, ax = sekil(6.0, 2.6)
ax.set_xlim(0, 11.0); ax.set_ylim(-0.9, 2.2); ax.set_aspect("equal"); ax.axis("off")
O = (1.4, 1.3); H1 = (0.55, 0.45); H2 = (2.25, 0.45)
atom(ax, *O, "O", (55, 125)); atom(ax, *H1, "H"); atom(ax, *H2, "H"); bag(ax, O, H1); bag(ax, O, H2)
C = (5.2, 1.0); O1 = (4.15, 1.0); O2 = (6.25, 1.0)
atom(ax, *C, "C"); atom(ax, *O1, "O", (90, 270)); atom(ax, *O2, "O", (90, 270)); bag(ax, O1, C, 2); bag(ax, C, O2, 2)
N1 = (8.7, 1.0); N2 = (9.75, 1.0)
atom(ax, *N1, "N", (180,)); atom(ax, *N2, "N", (0,)); bag(ax, N1, N2, 3)
for x, ad in ((1.4, "X"), (5.2, "Y"), (9.2, "Z")):
    ax.text(x, -0.6, ad, ha="center", fontsize=15, fontweight="bold", color=MAVI)
kaydet(fig, __file__)
