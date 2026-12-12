import sys; sys.path.insert(0, "tools")
from cizim import *

# A torbası: 4 yeşil, 5 mavi. Yeşil gelirse B (6Y, 3M), mavi gelirse C (2Y, 4M) torbasından çekilir.
fig, ax = sekil(6.4, 4.8)
ax.axis("off"); ax.set_xlim(-0.6, 10.4); ax.set_ylim(-0.6, 8.7)

def dal(p, q, etiket, yukari=True):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.6, shrinkA=14, shrinkB=14))
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    ax.text(mx - 0.15, my + (0.5 if yukari else -0.5), etiket, ha="center", va="center", fontsize=18, color=YAZI)

def harf(xy, ad):
    ax.text(*xy, ad, ha="center", va="center", fontsize=15, fontweight="bold", color=YESIL if ad == "Y" else MAVI)

kok = (0.0, 4)
ax.text(*kok, "A", ha="center", va="center", fontsize=15, color=YAZI,
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=SOLUK))
y1, m1 = (2.9, 6.2), (2.9, 1.8)
harf(y1, "Y"); harf(m1, "M")
ax.text(3.6, 6.2, "→ B", ha="left", va="center", fontsize=14, color=SOLUK)
ax.text(3.6, 1.8, "→ C", ha="left", va="center", fontsize=14, color=SOLUK)
dal(kok, y1, r"$\frac{4}{9}$"); dal(kok, m1, r"$\frac{5}{9}$", yukari=False)
yap = [((4.5, 6.2), "Y", r"$\frac{6}{9}$", 7.7, r"$\frac{4}{9}\cdot\frac{6}{9}=\frac{8}{27}$"),
       ((4.5, 6.2), "M", r"$\frac{3}{9}$", 4.9, r"$\frac{4}{9}\cdot\frac{3}{9}=\frac{4}{27}$"),
       ((4.5, 1.8), "Y", r"$\frac{2}{6}$", 3.1, r"$\frac{5}{9}\cdot\frac{2}{6}=\frac{5}{27}$"),
       ((4.5, 1.8), "M", r"$\frac{4}{6}$", 0.3, r"$\frac{5}{9}\cdot\frac{4}{6}=\frac{10}{27}$")]
for i, (p, ad, et, y, sonuc) in enumerate(yap):
    q = (7.0, y)
    harf(q, ad); dal(p, q, et, yukari=(i % 2 == 0))
    ax.text(7.6, y, sonuc, ha="left", va="center", fontsize=17, color=YESIL if ad == "Y" else YAZI)
ax.text(2.9, 8.4, "A'dan çekiliş", ha="center", fontsize=12, color=SOLUK)
ax.text(7.0, 8.4, "B ya da C'den çekiliş", ha="center", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
