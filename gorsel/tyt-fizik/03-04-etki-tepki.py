import sys; sys.path.insert(0, "tools")
from cizim import *

# Masadaki kitap. Etki-tepki çiftleri aynı renkte: G ile G' (kırmızı), N ile N' (mavi).
fig, ax = sekil(5.4, 5.0)
ax.set_aspect("equal"); ax.axis("off")
def ok(p, q, renk):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=renk, lw=2.6, mutation_scale=16), zorder=6)
# Masa
ax.add_patch(patches.Rectangle((-2.2, 1.6), 4.4, 0.3, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6, zorder=2))
for x in (-1.9, 1.7):
    ax.add_patch(patches.Rectangle((x, -0.2), 0.2, 1.8, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.4, zorder=2))
# Kitap
ax.add_patch(patches.Rectangle((-0.8, 1.9), 1.6, 0.6, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.6, zorder=3))
ax.text(0, 2.2, "Kitap", ha="center", va="center", fontsize=11, zorder=7)
# Yer (Dünya yüzeyi)
xx = np.linspace(-2.8, 2.8, 100); ax.plot(xx, -0.2 - 0.03 * xx**2, color=YESIL, lw=2)
ax.text(2.6, -0.75, "Dünya", color=YESIL, ha="right", fontsize=12)
# Kitaba etki edenler
ok((-0.55, 2.5), (-0.55, 3.65), MAVI); ax.text(-0.7, 3.45, "N", color=MAVI, ha="right", fontsize=13, weight="bold")
ok((0.55, 2.2), (0.55, 1.05), KIRMIZI); ax.text(0.7, 1.1, "G", color=KIRMIZI, fontsize=13, weight="bold")
# Masaya etki eden N'
ok((-0.55, 1.6), (-0.55, 0.45), MAVI); ax.text(-0.7, 0.6, "N'", color=MAVI, ha="right", fontsize=13, weight="bold")
# Dünya'ya etki eden G'
ok((0.55, -1.6), (0.55, -0.45), KIRMIZI); ax.text(0.7, -1.5, "G'", color=KIRMIZI, fontsize=13, weight="bold")
ax.set_xlim(-2.9, 2.9); ax.set_ylim(-1.8, 3.8)
kaydet(fig, __file__)
