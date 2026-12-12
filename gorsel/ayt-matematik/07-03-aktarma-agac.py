import sys; sys.path.insert(0, "tools")
from cizim import *

# I. torba: 3 kırmızı, 2 beyaz. II. torba: 4 kırmızı, 4 beyaz.
# I'den bir top II'ye atılır, sonra II'den bir top çekilir.
fig, ax = sekil(6.4, 4.8)
ax.axis("off"); ax.set_xlim(-0.8, 10.6); ax.set_ylim(-0.6, 8.7)

def dal(p, q, etiket, yukari=True):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.6, shrinkA=14, shrinkB=14))
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    ax.text(mx - 0.15, my + (0.5 if yukari else -0.5), etiket, ha="center", va="center", fontsize=18, color=YAZI)

def harf(xy, ad):
    ax.text(*xy, ad, ha="center", va="center", fontsize=15, fontweight="bold", color=KIRMIZI if ad == "K" else SOLUK)

kok = (0.0, 4)
ax.text(*kok, "I", ha="center", va="center", fontsize=15, color=YAZI, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=SOLUK))
k1, b1 = (2.7, 6.2), (2.7, 1.8)
harf(k1, "K"); harf(b1, "B")
ax.text(2.7, 5.35, "II: 5 K, 4 B", ha="center", va="center", fontsize=12, color=SOLUK)
ax.text(2.7, 0.95, "II: 4 K, 5 B", ha="center", va="center", fontsize=12, color=SOLUK)
dal(kok, k1, r"$\frac{3}{5}$"); dal(kok, b1, r"$\frac{2}{5}$", yukari=False)
yap = [((3.3, 6.2), "K", r"$\frac{5}{9}$", 7.7, r"$\frac{3}{5}\cdot\frac{5}{9}=\frac{15}{45}$"),
       ((3.3, 6.2), "B", r"$\frac{4}{9}$", 4.9, r"$\frac{3}{5}\cdot\frac{4}{9}=\frac{12}{45}$"),
       ((3.3, 1.8), "K", r"$\frac{4}{9}$", 3.1, r"$\frac{2}{5}\cdot\frac{4}{9}=\frac{8}{45}$"),
       ((3.3, 1.8), "B", r"$\frac{5}{9}$", 0.3, r"$\frac{2}{5}\cdot\frac{5}{9}=\frac{10}{45}$")]
for i, (p, ad, et, y, sonuc) in enumerate(yap):
    q = (6.8, y)
    harf(q, ad); dal(p, q, et, yukari=(i % 2 == 0))
    ax.text(7.4, y, sonuc, ha="left", va="center", fontsize=17, color=KIRMIZI if ad == "K" else YAZI)
ax.text(2.7, 8.4, "I'den II'ye atılan", ha="center", fontsize=12, color=SOLUK)
ax.text(6.8, 8.4, "II'den çekilen", ha="center", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
