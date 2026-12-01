import sys; sys.path.insert(0, "tools")
from cizim import *

# Merkez atomda ortaklanmamış elektron çifti olan (H2O, NH3) ve olmayan (BH3, CO2) moleküllerin Lewis yapıları.
def atom(ax, x, y, s, ciftler=(), renk=KIRMIZI):
    ax.text(x, y, s, ha="center", va="center", fontsize=20, fontweight="bold", zorder=4)
    for aci_ in ciftler:
        a = np.radians(aci_); cx, cy = x + 0.42 * np.cos(a), y + 0.42 * np.sin(a)
        dx, dy = -np.sin(a) * 0.09, np.cos(a) * 0.09
        for sgn in (1, -1):
            ax.add_patch(patches.Circle((cx + sgn * dx, cy + sgn * dy), 0.045, color=renk, zorder=5))

def bag(ax, a, b, kat=1, kes=0.3):
    (x1, y1), (x2, y2) = a, b
    L = np.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    for o in np.linspace(-(kat - 1) * 0.07, (kat - 1) * 0.07, kat):
        ax.plot([x1 + ux * kes - uy * o, x2 - ux * kes - uy * o], [y1 + uy * kes + ux * o, y2 - uy * kes + ux * o], color=YAZI, lw=1.8, zorder=3)

fig, ax = sekil(6.4, 3.4)
ax.set_xlim(0, 12.4); ax.set_ylim(-1.6, 3.4); ax.set_aspect("equal"); ax.axis("off")
# H2O
O = (1.4, 1.3); H1 = (0.55, 0.45); H2 = (2.25, 0.45)
atom(ax, *O, "O", (55, 125)); atom(ax, *H1, "H"); atom(ax, *H2, "H"); bag(ax, O, H1); bag(ax, O, H2)
# NH3
N = (4.3, 1.3); atom(ax, *N, "N", (90,))
for h in ((3.35, 1.0), (5.25, 1.0), (4.3, 0.25)):
    atom(ax, *h, "H"); bag(ax, N, h)
# BH3
B = (7.3, 1.3); atom(ax, *B, "B")
for h in ((6.35, 1.3), (8.25, 1.3), (7.3, 0.25)):
    atom(ax, *h, "H"); bag(ax, B, h)
# CO2
C = (10.6, 1.3); O1 = (9.55, 1.3); O2 = (11.65, 1.3)
atom(ax, *C, "C"); atom(ax, *O1, "O", (90, 270), renk=MAVI); atom(ax, *O2, "O", (90, 270), renk=MAVI)
bag(ax, O1, C, 2); bag(ax, C, O2, 2)
for x, ad in ((1.4, "H₂O"), (4.3, "NH₃"), (7.3, "BH₃"), (10.6, "CO₂")):
    ax.text(x, -0.45, ad, ha="center", fontsize=13, fontweight="bold")
for x, ad, r in ((2.85, "POLAR", KIRMIZI), (9.0, "APOLAR", YESIL)):
    ax.text(x, -1.3, ad, ha="center", fontsize=13, fontweight="bold", color=r)
ax.plot([5.85, 5.85], [-1.5, 3.2], color=CIZGI, lw=1.2, ls="--")
ax.text(2.85, 2.75, "Merkezde ortaklanmamış\nçift VAR", ha="center", fontsize=11, color=KIRMIZI)
ax.text(9.0, 2.75, "Merkezde ortaklanmamış\nçift YOK", ha="center", fontsize=11, color=YESIL)
kaydet(fig, __file__)
