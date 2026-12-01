import sys; sys.path.insert(0, "tools")
from cizim import *

# 200 g su 80 °C, 300 g su 20 °C; denge 44 °C. Sıcaklıklar zamanla 44 °C'ye yaklaşır.
fig, ax = sekil(5.6, 4.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
t = np.linspace(0, 10, 200); k = np.exp(-t / 1.8)
ax.set_xlim(0, 11.5); ax.set_ylim(0, 90)
ax.set_yticks([0, 20, 44, 80]); ax.set_xticks([])
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Zaman"); ax.set_ylabel("Sıcaklık (°C)")
ax.plot(t, 44 + 36 * k, color=KIRMIZI); ax.plot(t, 44 - 24 * k, color=MAVI)
ax.text(0.3, 83, "sıcak su (200 g) ısı verir", color=KIRMIZI, fontsize=11)
ax.text(0.3, 12, "soğuk su (300 g) ısı alır", color=MAVI, fontsize=11)
ax.plot([0, 11], [44, 44], ":", color=YESIL, lw=1.4)
ax.text(10.2, 48, "$T_d$", color=YESIL, fontsize=14)
kaydet(fig, __file__)
