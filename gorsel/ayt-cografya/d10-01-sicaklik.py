import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 10, soru 1: bir istasyonda 14 günlük en yüksek sıcaklıklar ve mevsim normali (varsayımsal veri)
gun = np.arange(1, 15)
tmax = [31, 34, 35, 34, 33, 32, 35, 35, 35, 35, 35, 31, 34, 35]
normal = 30

fig, ax = sekil(6.2, 4.1)
ax.bar(gun, tmax, 0.62, color=MAVI_ACIK, edgecolor=MAVI, linewidth=1)
for g, t in zip(gun, tmax):
    ax.text(g, t + 0.25, str(t), ha="center", va="bottom", fontsize=11, color=YAZI)
ax.axhline(normal, color=KIRMIZI, linestyle="--", linewidth=1.8, label="Mevsim normali: 30 °C")
ax.set_xticks(gun)
ax.set_xlim(0.3, 14.7); ax.set_ylim(26, 37); ax.set_yticks([26, 28, 30, 32, 34, 36])
ax.set_xlabel("Gün"); ax.set_ylabel("En yüksek sıcaklık (°C)")
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), frameon=False, fontsize=11)
fig.tight_layout()
kaydet(fig, __file__)
