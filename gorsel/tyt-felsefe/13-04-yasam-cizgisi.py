import sys; sys.path.insert(0, "tools")
from cizim import *

# Descartes, Spinoza ve Hobbes'un yaşam süreleri ve derste incelenen eserleri
fig, ax = sekil(6.5, 4.0)
ax.set_xlim(1575, 1700); ax.set_ylim(-0.9, 4.6); ax.axis("off")

kisiler = (
    ("Hobbes", 1588, 1679, 3.5, KIRMIZI, KIRMIZI_ACIK, 1651, "Leviathan (1651)"),
    ("Descartes", 1596, 1650, 2.2, MAVI, MAVI_ACIK, 1644, "Felsefenin İlkeleri (1644)"),
    ("Spinoza", 1632, 1677, 0.9, YESIL, YESIL_ACIK, 1677, "Etika (1677)"),
)
for ad, a, b, y, renk, dolgu, eser_yili, eser in kisiler:
    ax.add_patch(patches.Rectangle((a, y), b - a, 0.3, facecolor=dolgu, edgecolor=renk, lw=1.5))
    ax.text(a, y + 0.42, f"{ad} ({a}-{b})", ha="left", va="bottom", fontsize=10.5, fontweight="bold", color=renk)
    ax.plot(eser_yili, y + 0.15, "o", color=renk, markersize=7)
    ax.text(eser_yili, y - 0.12, eser, ha="right" if eser_yili > 1660 else "center", va="top", fontsize=9.5, color=renk)

ax.annotate("", xy=(1698, 0.05), xytext=(1578, 0.05), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.2))
for t in range(1580, 1700, 20):
    ax.plot([t, t], [-0.02, 0.12], color=SOLUK, lw=1)
    ax.text(t, -0.12, str(t), ha="center", va="top", fontsize=9, color=SOLUK)
ax.text(1637, -0.6, "Yıl", ha="center", va="top", fontsize=9, color=SOLUK)
kaydet(fig, __file__)
