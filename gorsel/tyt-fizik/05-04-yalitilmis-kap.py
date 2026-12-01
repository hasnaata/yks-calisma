import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda: ilk durum (T1 > T2), ısı sıcaktan soğuğa. Sağda: denge (iki cisim de Td).
fig, ax = sekil(6.2, 3.0)
ax.set_xlim(0, 13); ax.set_ylim(0, 6.2); ax.axis("off"); ax.set_aspect("equal")
for x0, baslik in ((0.2, "Önce"), (6.9, "Isıl dengede")):
    ax.add_patch(patches.FancyBboxPatch((x0, 0.6), 5.9, 4.2, boxstyle="round,pad=0.05", fc="#f4f2ec", ec=SOLUK, lw=2.5, ls="--"))
    ax.text(x0 + 2.95, 5.3, baslik, ha="center", fontsize=13, fontweight="bold")
    ax.text(x0 + 2.95, 0.15, "ısıca yalıtılmış kap", ha="center", fontsize=10, color=SOLUK)
# Önce
ax.add_patch(patches.Rectangle((0.6, 1.5), 2.2, 2.2, fc=KIRMIZI_ACIK, ec=KIRMIZI, lw=2))
ax.add_patch(patches.Rectangle((2.8, 1.5), 2.2, 2.2, fc=MAVI_ACIK, ec=MAVI, lw=2))
ax.text(1.7, 3.05, "Sıcak", ha="center", color=KIRMIZI, fontsize=12, fontweight="bold")
ax.text(1.7, 2.1, "$T_1$", ha="center", color=KIRMIZI, fontsize=15)
ax.text(3.9, 3.05, "Soğuk", ha="center", color=MAVI, fontsize=12, fontweight="bold")
ax.text(3.9, 2.1, "$T_2$", ha="center", color=MAVI, fontsize=15)
ax.annotate("", xy=(4.0, 4.25), xytext=(1.6, 4.25), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2.4, mutation_scale=18))
ax.text(2.8, 4.45, "ısı", ha="center", color=SARI, fontsize=11)
# Sonra
for x in (7.3, 9.5):
    ax.add_patch(patches.Rectangle((x, 1.5), 2.2, 2.2, fc=YESIL_ACIK, ec=YESIL, lw=2))
    ax.text(x + 1.1, 2.45, "$T_d$", ha="center", color=YESIL, fontsize=15)
ax.text(9.85, 4.2, "ısı akışı yok", ha="center", color=YESIL, fontsize=11)
kaydet(fig, __file__)
