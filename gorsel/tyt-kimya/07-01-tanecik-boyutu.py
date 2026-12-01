import sys; sys.path.insert(0, "tools")
from cizim import *

# Tanecik boyutu ekseni (logaritmik): çözelti < 1 nm < kolloid < 1000 nm < heterojen
fig, ax = sekil(6.4, 3.9)
ax.axis("off"); ax.set_xlim(-4.2, 5.9); ax.set_ylim(-4.3, 1.6)
bant = [(-1.7, 0.0, MAVI_ACIK, MAVI, "Çözelti"), (0.0, 3.0, YESIL_ACIK, YESIL, "Kolloid"), (3.0, 5.6, SARI_ACIK, SARI, "Heterojen")]
for a, b, fc, ec, ad in bant:
    ax.add_patch(patches.Rectangle((a, 0), b - a, 0.9, fc=fc, ec=ec, lw=1.4))
    ax.text((a + b) / 2, 0.45, ad, ha="center", va="center", fontsize=12.5, fontweight="bold", color=ec)
ax.annotate("", xy=(5.8, 0), xytext=(-1.8, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
for t, ust, alt in ((0, "1 nm", "10$^{-9}$ m"), (3, "1000 nm", "10$^{-6}$ m")):
    ax.plot([t, t], [-0.12, 0.12], color=YAZI, lw=1.6)
    ax.text(t, -0.22, ust, ha="center", va="top", fontsize=11.5)
    ax.text(t, -0.68, alt, ha="center", va="top", fontsize=11, color=SOLUK)
ax.text(5.8, 1.15, "tanecik boyutu", ha="right", fontsize=11, color=SOLUK)
satirlar = [("Işık demeti", "saçılmaz", "saçılır", "saçılır"),
            ("Bekletince", "çökmez", "çökmez", "çökebilir"),
            ("Süzgeç kâğıdı", "geçer", "geçer", "tutabilir")]
xs = (-0.85, 1.5, 4.3)
for k, (bas, *d) in enumerate(satirlar):
    y = -1.75 - k * 0.85
    ax.text(-4.15, y, bas, ha="left", va="center", fontsize=11.5, color=SOLUK)
    for x, v, (_, _, _, ec, _) in zip(xs, d, bant):
        ax.text(x, y, v, ha="center", va="center", fontsize=11.5, color=ec)
kaydet(fig, __file__)
