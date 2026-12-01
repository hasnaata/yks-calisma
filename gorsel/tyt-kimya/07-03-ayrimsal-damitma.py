import sys; sys.path.insert(0, "tools")
from cizim import *

# Aseton (KN 56 °C) – su (KN 100 °C) karışımının ayrımsal damıtılması:
# kolonun tepesindeki termometrenin okuduğu sıcaklık. Şematik (ideal ayırma).
fig, ax = sekil(6.2, 4.0)
t = [0, 4, 14, 18, 30]; T = [20, 56, 56, 100, 100]
ax.plot(t, T, color=MAVI, lw=2.6)
ax.axvspan(4, 14, color=SARI_ACIK, zorder=0); ax.axvspan(18, 30, color=MAVI_ACIK, zorder=0)
ax.set_xlim(0, 31); ax.set_ylim(0, 125)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_yticks([20, 56, 100]); ax.set_xticks([0, 10, 20, 30])
ax.set_ylabel("Kolon tepesindeki sıcaklık (°C)", fontsize=11.5); ax.set_xlabel("Zaman (dk)")
ax.text(9, 62, "aseton toplanıyor", ha="center", va="bottom", fontsize=11, color=SARI)
ax.text(24, 106, "su toplanıyor", ha="center", va="bottom", fontsize=11, color=MAVI)
ax.text(16.6, 74, "aseton\nbitti", ha="left", va="center", fontsize=10.5, color=SOLUK, linespacing=1.0)
kaydet(fig, __file__)
