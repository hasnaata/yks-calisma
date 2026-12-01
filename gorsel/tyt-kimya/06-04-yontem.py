import sys; sys.path.insert(0, "tools")
from cizim import *

# Tepkime hesabının sabit yolu: verilen miktar -> molü -> katsayı oranı -> istenenin molü -> istenen miktar
fig, ax = sekil(5.6, 6.2)
ax.axis("off"); ax.set_xlim(0, 10.2); ax.set_ylim(0, 11)
kutular = [("Verilen maddenin miktarı", "kütle (g), gaz hacmi (L), tanecik", MAVI_ACIK, MAVI),
           ("Verilen maddenin molü", "", MAVI_ACIK, MAVI),
           ("İstenen maddenin molü", "", YESIL_ACIK, YESIL),
           ("İstenen miktar", "g, L ya da tanecik olarak yaz", YESIL_ACIK, YESIL)]
ys = [9.8, 6.9, 4.0, 1.1]
for (ust, alt, dolgu, kenar), y in zip(kutular, ys):
    ax.add_patch(patches.FancyBboxPatch((0.2, y - 0.7), 6.8, 1.4, boxstyle="round,pad=0.05,rounding_size=0.25", fc=dolgu, ec=kenar, lw=1.6))
    ax.text(3.6, y + (0.22 if alt else 0), ust, ha="center", va="center", fontsize=12, fontweight="bold", color=kenar)
    if alt: ax.text(3.6, y - 0.33, alt, ha="center", va="center", fontsize=10, color=SOLUK)
oklar = [("÷ M$_A$   ÷ 22,4   ÷ N$_A$", "mole çevir", MAVI),
         ("× katsayı oranı", "denkleşmiş denklem", KIRMIZI),
         ("× M$_A$   × 22,4   × N$_A$", "istenene çevir", YESIL)]
for (u, a, r), y1, y2 in zip(oklar, ys[:-1], ys[1:]):
    ax.annotate("", xy=(3.6, y2 + 0.78), xytext=(3.6, y1 - 0.78), arrowprops=dict(arrowstyle="-|>", color=r, lw=2, mutation_scale=16))
    ym = (y1 + y2) / 2
    ax.text(3.95, ym + 0.2, u, fontsize=11.5, color=r, va="center", fontweight="bold")
    ax.text(3.95, ym - 0.32, a, fontsize=10, color=SOLUK, va="center")
ax.text(7.5, 5.45, "Köprü\nher zaman\nmoldür.", fontsize=11, color=KIRMIZI, va="center", ha="left")
kaydet(fig, __file__)
