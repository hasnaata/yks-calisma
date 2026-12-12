import sys; sys.path.insert(0, "tools")
from cizim import *

# Romanın planı: serim, düğüm, çözüm boyunca merakın (gerilimin) değişimi (şematik eğri)
fig, ax = sekil(6.4, 3.2)
x = np.linspace(0, 10, 400)
y = np.where(x < 2, 1 + 0.15 * x,
     np.where(x < 8.2, 1.3 + 3.2 * np.clip((x - 2) / 6.2, 0, None) ** 1.6, 4.5 - 3.0 * (x - 8.2) / 1.8))
ax.plot(x, y, color=MAVI)
for a, b, renk, ad, alt in ((0, 2, SARI_ACIK, "Serim", "kişiler ve mekân\ntanıtılır"),
                            (2, 8.2, MAVI_ACIK, "Düğüm", "en geniş bölüm,\nolaylar gelişir"),
                            (8.2, 10, YESIL_ACIK, "Çözüm", "merak\ngiderilir")):
    ax.axvspan(a, b, color=renk, zorder=0)
    ax.text((a + b) / 2, 5.25, ad, ha="center", va="bottom", fontsize=11.5, fontweight="bold")
    ax.text((a + b) / 2, -0.25, alt, ha="center", va="top", fontsize=9, color=SOLUK)
ax.set_xlim(0, 10); ax.set_ylim(-1.6, 6)
ax.axis("off")
ax.text(6.3, 3.75, "merak artar", fontsize=10, color=MAVI, ha="right")
kaydet(fig, __file__)
