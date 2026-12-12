import sys; sys.path.insert(0, "tools")
from cizim import *

# Üstte kıvrılma (antiklinal, senklinal), altta kırılma (horst, graben). Şematik kesit, ölçeksiz.
fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.3, 5.4))
renk = ["#e8d3a9", "#d9b98a", "#c99f6e", "#b8875a"]
# kıvrım
x = np.linspace(0, 10, 400)
a1.fill_between(x, -2, 1.1 * np.sin((x - 1) * np.pi / 4), color=renk[0], lw=0)
for i, r in enumerate(renk):
    alt = 1.1 * np.sin((x - 1) * np.pi / 4) + 0.7 * i
    ust = alt + 0.7
    a1.fill_between(x, alt, ust, color=r, lw=0)
    a1.plot(x, ust, color="white", lw=0.8)
a1.annotate("", xy=(3.2, 1.6), xytext=(0.2, 1.6), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.2))
a1.annotate("", xy=(6.8, 1.6), xytext=(9.8, 1.6), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.2))
a1.text(3, 4.35, "Antiklinal", ha="center", fontsize=12)
a1.text(7, 2.55, "Senklinal", ha="center", fontsize=12)
a1.text(5, 0.05, "Yan basınç", ha="center", fontsize=11, color=KIRMIZI)
a1.set_xlim(0, 10); a1.set_ylim(-0.6, 4.9); a1.axis("off")
a1.set_title("Kıvrılma", fontsize=13, loc="left", color=MAVI)
# kırık: iki fay arasındaki blok çökmüş (graben), yanlar yüksekte kalmış (horst)
kal = 0.7
f1 = lambda y: 3.7 - 0.25 * y; f2 = lambda y: 6.3 + 0.25 * y   # faylar aşağı doğru içe eğik
def dortgen(ax, xa0, xa1, xu0, xu1, ya, yu, r):
    ax.add_patch(patches.Polygon([(xa0, ya), (xa1, ya), (xu1, yu), (xu0, yu)], closed=True, facecolor=r, edgecolor="white", lw=0.8))
d = -1.3
for i, r in enumerate(renk[::-1]):
    ya, yu = i * kal, (i + 1) * kal
    dortgen(a2, 0, f1(ya), 0, f1(yu), ya, yu, r)
    dortgen(a2, f2(ya), 10, f2(yu), 10, ya, yu, r)
    dortgen(a2, f1(ya + d), f2(ya + d), f1(yu + d), f2(yu + d), ya + d, yu + d, r)
for f in (f1, f2):
    a2.plot([f(-1.3), f(2.9)], [-1.3, 2.9], color=KIRMIZI, lw=2)
a2.text(1.5, 3.05, "Horst", ha="center", fontsize=12)
a2.text(8.5, 3.05, "Horst", ha="center", fontsize=12)
a2.text(5, 1.75, "Graben", ha="center", fontsize=12)
a2.text(4.2, -1.05, "Fay", fontsize=11, color=KIRMIZI, ha="left")
a2.set_xlim(0, 10); a2.set_ylim(-1.5, 3.6); a2.axis("off")
a2.set_title("Kırılma", fontsize=13, loc="left", color=MAVI)
fig.tight_layout()
kaydet(fig, __file__)
