import sys; sys.path.insert(0, "tools")
from cizim import *

# Karanlık bir duvara düşen kırmızı, yeşil ve mavi spot ışıkları (eşit şiddet): ışıklar toplanır.
fig, ax = sekil(4.6, 4.4)
N = 600; x = np.linspace(-2.6, 2.6, N); X, Y = np.meshgrid(x, x)
merkez = {"k": (0, 0.7), "y": (-0.75, -0.6), "m": (0.75, -0.6)}; R = 1.35
ic = {a: (X - c[0]) ** 2 + (Y - c[1]) ** 2 <= R ** 2 for a, c in merkez.items()}
img = np.zeros((N, N, 3)) + np.array([0.13, 0.14, 0.16])
for kanal, a in enumerate("kym"):
    img[..., kanal] = np.where(ic[a], 1.0, img[..., kanal])
# bir kanal yanıyorsa diğer kanallardaki zemin rengini sıfırla
herhangi = ic["k"] | ic["y"] | ic["m"]
for kanal, a in enumerate("kym"):
    img[..., kanal] = np.where(herhangi & ~ic[a], 0.0, img[..., kanal])
ax.imshow(img, extent=(-2.6, 2.6, -2.6, 2.6), origin="lower", interpolation="bilinear")
etiket = [((0, 1.5), "kırmızı", "white"), ((-1.45, -1.05), "yeşil", YAZI), ((1.45, -1.05), "mavi", "white"),
          ((-0.8, 0.35), "sarı", YAZI), ((0.8, 0.35), "magenta", "white"), ((0, -1.2), "cyan", YAZI), ((0, -0.12), "beyaz", YAZI)]
for (px, py), ad, renk in etiket:
    ax.text(px, py, ad, ha="center", va="center", fontsize=11, color=renk, fontweight="bold")
ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2.6, 2.6); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
