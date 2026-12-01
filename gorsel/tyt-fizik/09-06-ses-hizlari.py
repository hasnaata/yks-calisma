import sys; sys.path.insert(0, "tools")
from cizim import *

# Sesin bazı ortamlardaki sürati (m/s), yatay çubuk grafik. Değerler MEB konu özetindeki tablodan.
ad = ["Hava (0 °C)", "Hava (20 °C)", "Su (25 °C)", "Deniz suyu (25 °C)", "Demir"]
v = [331, 343, 1493, 1533, 5000]
renk = [MAVI_ACIK, MAVI_ACIK, YESIL_ACIK, YESIL_ACIK, SARI_ACIK]
kenar = [MAVI, MAVI, YESIL, YESIL, SARI]
fig, ax = sekil(6.2, 3.6)
y = np.arange(len(v))[::-1]
ax.barh(y, v, color=renk, edgecolor=kenar, linewidth=1.4, height=0.62)
for yi, vi in zip(y, v):
    ax.text(vi + 70, yi, f"{vi}", va="center", fontsize=12)
ax.set_yticks(y); ax.set_yticklabels(ad, fontsize=12)
ax.tick_params(axis="y", length=0, colors=YAZI)
ax.set_xlim(0, 5800); ax.set_xticks([0, 1000, 2000, 3000, 4000, 5000])
ax.set_xlabel("Sesin sürati (m/s)")
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.grid(True, axis="x", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
ax.text(900, 3.5, "gaz", ha="left", va="center", fontsize=11, color=MAVI)
ax.text(2050, 1.5, "sıvı", ha="left", va="center", fontsize=11, color=YESIL)
ax.text(2500, 0, "katı", ha="center", va="center", fontsize=11, color=SARI)
kaydet(fig, __file__)
