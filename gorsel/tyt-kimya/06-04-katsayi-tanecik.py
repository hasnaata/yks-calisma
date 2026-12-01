import sys; sys.path.insert(0, "tools")
from cizim import *

# N2 + 3H2 -> 2NH3: tanecik resmi ve altında katsayının anlamları (molekül, mol, kütle, NK hacim)
fig, ax = sekil(6.4, 4.6)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-3.4, 13.4); ax.set_ylim(-6.6, 3.2)

def n2(x, y):
    for d in (-0.24, 0.24): ax.add_patch(patches.Circle((x + d, y), 0.3, fc=MAVI_ACIK, ec=MAVI, lw=1.3))
def h2(x, y):
    for d in (-0.15, 0.15): ax.add_patch(patches.Circle((x + d, y), 0.18, fc="white", ec=SOLUK, lw=1.2))
def nh3(x, y):
    ax.add_patch(patches.Circle((x, y), 0.3, fc=MAVI_ACIK, ec=MAVI, lw=1.3, zorder=3))
    for a in (90, 210, 330):
        r = np.radians(a); ax.add_patch(patches.Circle((x + 0.38 * np.cos(r), y + 0.38 * np.sin(r)), 0.17, fc="white", ec=SOLUK, lw=1.1, zorder=4))

n2(1.6, 1.0)
for y in (2.0, 1.0, 0.0): h2(5.2, y)
nh3(10.2, 1.9); nh3(10.2, 0.1)
ax.text(3.4, 1.0, "+", fontsize=20, ha="center", va="center")
ax.annotate("", xy=(8.9, 1.0), xytext=(6.6, 1.0), arrowprops=dict(arrowstyle="->", color=YAZI, lw=1.8))
for x, t in ((1.6, "1 N$_2$"), (5.2, "3 H$_2$"), (10.2, "2 NH$_3$")):
    ax.text(x, -0.9, t, ha="center", fontsize=14, fontweight="bold")

satirlar = [("Molekül", ("1 tane", "3 tane", "2 tane"), YAZI),
            ("Mol", ("1 mol", "3 mol", "2 mol"), MAVI),
            ("Kütle", ("28 g", "6 g", "34 g"), YESIL),
            ("Hacim (NK)", ("22,4 L", "67,2 L", "44,8 L"), SARI)]
for i, (ad, degerler, renk) in enumerate(satirlar):
    y = -2.0 - i * 1.1
    ax.text(-3.3, y, ad, fontsize=11.5, color=SOLUK, va="center")
    for x, d in zip((1.6, 5.2, 10.2), degerler):
        ax.text(x, y, d, ha="center", va="center", fontsize=12.5, color=renk)
ax.text(5.6, -6.3, "Kütle: 28 + 6 = 34 g, korunur.   Mol: 4 → 2, korunmaz.", ha="center", fontsize=11.5, color=YAZI)
kaydet(fig, __file__)
