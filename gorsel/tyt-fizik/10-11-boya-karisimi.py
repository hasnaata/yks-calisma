import sys; sys.path.insert(0, "tools")
from cizim import *

# Beyaz kâğıt üzerinde cyan, magenta ve sarı boya: her boya bir ana rengi soğurur, karışımlar daha koyulaşır.
fig, ax = sekil(4.6, 4.4)
N = 600; x = np.linspace(-2.6, 2.6, N); X, Y = np.meshgrid(x, x)
merkez = {"c": (0, 0.7), "s": (-0.75, -0.6), "m": (0.75, -0.6)}; R = 1.35
ic = {a: (X - c[0]) ** 2 + (Y - c[1]) ** 2 <= R ** 2 for a, c in merkez.items()}
img = np.ones((N, N, 3))
# cyan kırmızıyı (kanal 0), magenta yeşili (kanal 1), sarı maviyi (kanal 2) soğurur
for kanal, a in ((0, "c"), (1, "m"), (2, "s")):
    img[..., kanal] = np.where(ic[a], 0.0, img[..., kanal])
img = np.clip(img, 0.08, 1)
ax.imshow(img, extent=(-2.6, 2.6, -2.6, 2.6), origin="lower", interpolation="bilinear")
ax.add_patch(patches.Rectangle((-2.55, -2.55), 5.1, 5.1, fill=False, ec=CIZGI, lw=1))
etiket = [((0, 1.5), "cyan", YAZI), ((-1.45, -1.05), "sarı", YAZI), ((1.3, -1.3), "magenta", "white"),
          ((-0.8, 0.35), "yeşil", "white"), ((0.8, 0.35), "mavi", "white"), ((0, -1.2), "kırmızı", "white"), ((0, -0.12), "siyah", "white")]
for (px, py), ad, renk in etiket:
    ax.text(px, py, ad, ha="center", va="center", fontsize=11, color=renk, fontweight="bold")
ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2.6, 2.6); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
