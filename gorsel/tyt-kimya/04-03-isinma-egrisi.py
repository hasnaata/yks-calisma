import sys; sys.path.insert(0, "tools")
from cizim import *

# Saf suyun 1 atm'de ısınma eğrisi: −20 °C buzdan 120 °C buhara (zaman ekseni şematik)
fig, ax = sekil(6.2, 4.2)
t = [0, 1, 3, 5, 9, 10]
T = [-20, 0, 0, 100, 100, 120]
ax.plot(t, T, color=MAVI, lw=2.6)
ax.set_xlim(0, 10.6); ax.set_ylim(-45, 150)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xticks([]); ax.set_yticks([-20, 0, 100, 120]); ax.set_yticklabels(["−20", "0", "100", "120"])
ax.set_ylabel("Sıcaklık (°C)"); ax.set_xlabel("Zaman")
ax.axhline(0, color=CIZGI, lw=0.8, ls="--"); ax.axhline(100, color=CIZGI, lw=0.8, ls="--")
bolgeler = [(0, 1, "I", "katı", True), (1, 3, "II", "katı +\nsıvı", False), (3, 5, "III", "sıvı", True),
            (5, 9, "IV", "sıvı + gaz", False), (9, 10, "V", "gaz", True)]
for a, b, no, ad, homo in bolgeler:
    renk = YESIL if homo else SARI
    ax.axvspan(a, b, color=YESIL_ACIK if homo else SARI_ACIK, alpha=0.8, zorder=0, lw=0)
    ax.text((a + b) / 2, 138, no, ha="center", fontsize=12, fontweight="bold", color=renk)
for x, y, ad in ((0.5, -36, "katı"), (2, 12, "katı + sıvı"), (4.15, 30, "sıvı"), (7, 112, "sıvı + gaz"), (9.5, 85, "gaz")):
    ax.text(x, y, ad, ha="center", fontsize=10.5, color=YAZI)
ax.text(2, -14, "erime: 0 °C", ha="center", fontsize=10, color=SOLUK)
ax.text(7, 86, "kaynama: 100 °C", ha="center", fontsize=10, color=SOLUK)
ax.plot([], [], "s", color=YESIL_ACIK, markersize=11, label="homojen (tek hâl)")
ax.plot([], [], "s", color=SARI_ACIK, markersize=11, label="heterojen (iki hâl)")
ax.legend(loc="upper left", bbox_to_anchor=(0, -0.08), ncol=2, frameon=False, fontsize=10.5)
kaydet(fig, __file__)
