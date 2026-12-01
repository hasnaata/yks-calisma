import sys; sys.path.insert(0, "tools")
from cizim import *

# 2KClO3(k) --ısı--> 2KCl(k) + 3O2(g) denkleminin parçaları
fig, ax = sekil(6.4, 3.6)
ax.axis("off"); ax.set_xlim(0, 12); ax.set_ylim(-0.5, 7)

y = 3.6
ax.text(0.3, y, "2KClO₃(k)", fontsize=17, va="center", fontweight="bold", color=MAVI)
ax.annotate("", xy=(6.0, y), xytext=(3.7, y), arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=2, mutation_scale=18))
ax.text(4.85, y + 0.45, "ısı", fontsize=13, ha="center", color=SARI, fontweight="bold")
ax.text(6.3, y, "2KCl(k) + 3O₂(g)", fontsize=17, va="center", fontweight="bold", color=YESIL)

# Kıvrımlı parantez yerine alt çizgiler
ax.plot([0.3, 3.3], [2.85, 2.85], color=MAVI, lw=2)
ax.text(1.8, 2.3, "Girenler (reaktifler)", ha="center", fontsize=11.5, color=MAVI)
ax.plot([6.3, 11.7], [2.85, 2.85], color=YESIL, lw=2)
ax.text(9.0, 2.3, "Ürünler", ha="center", fontsize=11.5, color=YESIL)

# Üst açıklamalar
ax.annotate("Katsayı", xy=(0.45, 4.1), xytext=(0.3, 6.2), fontsize=11.5, color=YAZI,
            arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.2))
ax.annotate("Tepkime şartı", xy=(4.85, 4.35), xytext=(3.6, 6.2), fontsize=11.5, color=SARI,
            arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.2))
ax.annotate("Fiziksel hâl", xy=(11.35, 4.05), xytext=(9.0, 6.2), fontsize=11.5, color=YAZI,
            arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.2))
ax.text(4.85, 0.9, "Ok: tepkimenin yönü", ha="center", fontsize=11.5, color=YAZI)
ax.plot([4.85, 4.85], [1.35, 3.25], color=SOLUK, lw=1.2, ls=":")
ax.text(6.0, -0.1, "(k) katı · (s) sıvı · (g) gaz · (suda) çözelti", ha="center", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
