import sys; sys.path.insert(0, "tools")
from cizim import *

# Ses şiddeti I (W/m²) ile ses düzeyi L = 10·log(I / 10⁻¹²) (dB). Şiddet 1000 katına çıkınca düzey 30 dB artar.
fig, ax = sekil(6.2, 2.7)
ax.set_xlim(-16, 130); ax.set_ylim(-1.6, 1.9); ax.axis("off")
ax.add_patch(patches.FancyBboxPatch((0, -0.18), 120, 0.36, boxstyle="round,pad=0,rounding_size=0.15", facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.2))
etiket = ["10⁻¹²", "10⁻⁹", "10⁻⁶", "10⁻³", "1"]
for i, L in enumerate(range(0, 121, 30)):
    ax.plot([L, L], [-0.28, 0.28], color=MAVI, lw=1.6)
    ax.text(L, 0.45, etiket[i], ha="center", va="bottom", fontsize=13, color=YAZI)
    ax.text(L, -0.42, f"{L}", ha="center", va="top", fontsize=13, color=MAVI)
ax.text(-14, 0.45, "I", fontsize=13, color=YAZI, va="bottom", style="italic")
ax.text(-14, -0.42, "L", fontsize=13, color=MAVI, va="top", style="italic")
for a in range(0, 90, 30):
    ax.annotate("", xy=(a + 29, 1.35), xytext=(a + 1, 1.35), arrowprops=dict(arrowstyle="->", color=SARI, lw=1.3))
    ax.text(a + 15, 1.45, "×1000", ha="center", va="bottom", fontsize=11, color=SARI)
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(0, -1.05, "işitme eşiği", ha="center", fontsize=11, color=YESIL, bbox=kutu)
ax.text(120, -1.05, "zarar sınırı", ha="center", fontsize=11, color=KIRMIZI, bbox=kutu)
ax.text(60, -1.05, "(dB)", ha="center", fontsize=11, color=SOLUK)
ax.text(60, 0.95, "(W/m²)", ha="center", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
