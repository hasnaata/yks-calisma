import sys; sys.path.insert(0, "tools")
from cizim import *

# Torbada 5 kırmızı (K), 3 mavi (M) top; iadesiz iki çekim
fig, ax = sekil(6.2, 4.6)
ax.axis("off"); ax.set_xlim(-0.3, 10.2); ax.set_ylim(-0.6, 8.6)

def dal(p, q, etiket, renk=SOLUK, yukari=True):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.6, shrinkA=10, shrinkB=12))
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    ax.text(mx - 0.15, my + (0.45 if yukari else -0.45), etiket, ha="center", va="center", fontsize=18, color=YAZI)

kok = (0.3, 4)
ax.text(*kok, "Başla", ha="center", va="center", fontsize=12, color=SOLUK)
k1, m1 = (3.3, 6.2), (3.3, 1.8)
ax.text(*k1, "K", ha="center", va="center", fontsize=15, color=KIRMIZI, fontweight="bold")
ax.text(*m1, "M", ha="center", va="center", fontsize=15, color=MAVI, fontweight="bold")
dal(kok, k1, r"$\frac{5}{8}$"); dal(kok, m1, r"$\frac{3}{8}$", yukari=False)
yap = [(k1, "K", r"$\frac{4}{7}$", 7.6, r"$\frac{5}{8}\cdot\frac{4}{7}=\frac{20}{56}$"),
       (k1, "M", r"$\frac{3}{7}$", 5.0, r"$\frac{5}{8}\cdot\frac{3}{7}=\frac{15}{56}$"),
       (m1, "K", r"$\frac{5}{7}$", 3.0, r"$\frac{3}{8}\cdot\frac{5}{7}=\frac{15}{56}$"),
       (m1, "M", r"$\frac{2}{7}$", 0.4, r"$\frac{3}{8}\cdot\frac{2}{7}=\frac{6}{56}$")]
for i, (p, ad, et, y, sonuc) in enumerate(yap):
    q = (6.0, y)
    ax.text(*q, ad, ha="center", va="center", fontsize=15, color=KIRMIZI if ad == "K" else MAVI, fontweight="bold")
    dal(p, q, et, yukari=(i % 2 == 0))
    ax.text(6.7, y, sonuc, ha="left", va="center", fontsize=17, color=YESIL if i == 0 else YAZI)
ax.text(3.3, 8.3, "1. çekiliş", ha="center", fontsize=12, color=SOLUK)
ax.text(6.0, 8.3, "2. çekiliş", ha="center", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
