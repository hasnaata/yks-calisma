import sys; sys.path.insert(0, "tools")
from cizim import *

# Dik kenarları √3 ve 1, hipotenüsü 2 olan dik üçgen; α = 30°
fig, ax = sekil(5.2, 2.6)
ax.axis("off"); ax.set_aspect("equal")
a, b = np.sqrt(3), 1.0
O, A, B = (0, 0), (a, 0), (a, b)
ax.add_patch(patches.Polygon([O, A, B], closed=True, fill=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
ax.add_patch(patches.Rectangle((a - 0.12, 0), 0.12, 0.12, fill=False, edgecolor=MAVI, lw=1.2))
aci(ax, O, A, B, r=0.45, ad="α", renk=KIRMIZI)
ax.text(a / 2, -0.12, "a = √3", ha="center", va="top", fontsize=13)
ax.text(a + 0.08, b / 2, "b = 1", ha="left", va="center", fontsize=13)
ax.text(a / 2 - 0.05, b / 2 + 0.02, "√(a² + b²) = 2", ha="right", va="bottom", fontsize=13, rotation=0)
ax.text(3.0, 0.75, "cos α = √3/2", fontsize=13, color=KIRMIZI)
ax.text(3.0, 0.35, "sin α = 1/2", fontsize=13, color=KIRMIZI)
ax.text(3.0, -0.05, "α = 30°", fontsize=13, color=KIRMIZI)
ax.set_xlim(-1.6, 4.5); ax.set_ylim(-0.45, 1.2)
kaydet(fig, __file__)
