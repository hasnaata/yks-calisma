import sys; sys.path.insert(0, "tools")
from cizim import *

# r = 4. A 205°, B 270°, C 335°, D 90°. m(AOC) = 130° (küçük AC yayı B'yi içerir). m(ADC) = 65°, m(ABC) = 115°.
r = 4; O = np.array([0.0, 0.0]); P = lambda t: r * np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
A, B, C, D = P(205), P(270), P(335), P(90)
def acisi(K, X, Y):
    a, b = X - K, Y - K; return np.degrees(np.arccos(a @ b / np.linalg.norm(a) / np.linalg.norm(b)))
print("AOC", acisi(O, A, C), "ADC", acisi(D, A, C), "ABC", acisi(B, A, C))
fig, ax = sekil(4.4, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, r, fill=False, color=YAZI, lw=2))
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(O, A), color=YESIL, ls="--", lw=1.6); ax.plot(*zip(O, C), color=YESIL, ls="--", lw=1.6)
aci(ax, O, A, C, r=0.6, ad="130°", renk=YESIL)
aci(ax, B, A, C, r=0.6, ad="?", renk=MAVI)
nokta(ax, *O, "O", dx=-0.25, dy=0.3)
nokta(ax, *A, "A", dx=-0.6, dy=-0.35); nokta(ax, *B, "B", dx=-0.2, dy=-0.6)
nokta(ax, *C, "C", dx=0.2, dy=-0.35); nokta(ax, *D, "D", dx=-0.2, dy=0.3)
ax.set_xlim(-4.7, 4.7); ax.set_ylim(-4.8, 4.8)
kaydet(fig, __file__)
