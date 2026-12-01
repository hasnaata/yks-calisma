import sys; sys.path.insert(0, "tools")
from cizim import *

# Beyaz ışık ince kenarlı mercekten geçince renklere ayrılır: mor en çok kırılır, kırmızı en az.
# Odak uzaklıkları anlatım için abartılmıştır: f_mor = 3,0, f_yeşil = 3,5, f_kırmızı = 4,0 birim.
MOR = "#6b3fa0"
fig, ax = sekil(6.2, 2.9)
H = 1.6; y = np.linspace(-H, H, 80); w = 0.3 * (1 - (y / H) ** 2) + 0.03
ax.fill(np.r_[w, -w[::-1]], np.r_[y, y[::-1]], color=MAVI_ACIK, ec=MAVI, lw=1.8, zorder=2)
ax.plot([-3.4, 5.6], [0, 0], color=SOLUK, lw=1, ls=(0, (4, 3)), zorder=1)
for h in (1.2, -1.2):
    ax.plot([-3.2, 0], [h, h], color=SOLUK, lw=3.2, zorder=3)
    ax.annotate("", xy=(-1.6, h), xytext=(-2.0, h), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=2, mutation_scale=14), zorder=4)
    for f, renk in ((3.0, MOR), (3.5, YESIL), (4.0, KIRMIZI)):
        x1 = 5.0; ax.plot([0, x1], [h, h - h / f * x1], color=renk, lw=1.6, zorder=3)
ax.text(-3.2, 1.45, "beyaz ışık", fontsize=11, color=YAZI)
for f, renk, ad, dy in ((3.0, MOR, r"$F_{\mathrm{mor}}$", 0.25), (4.0, KIRMIZI, r"$F_{\mathrm{kırmızı}}$", 0.25)):
    ax.plot(f, 0, "o", color=renk, markersize=6, zorder=5)
ax.text(2.85, -0.55, r"$F_{\mathrm{mor}}$", color=MOR, fontsize=13, ha="center", va="top",
        bbox=dict(facecolor="white", edgecolor="none", pad=0.2), zorder=6)
ax.text(4.25, 0.5, r"$F_{\mathrm{kırmızı}}$", color=KIRMIZI, fontsize=13, ha="center", va="bottom",
        bbox=dict(facecolor="white", edgecolor="none", pad=0.2), zorder=6)
ax.set_xlim(-3.5, 5.7); ax.set_ylim(-1.9, 1.9); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
