import sys; sys.path.insert(0, "tools")
from cizim import *

# 0 °C'de 100 g buz + 20 °C'de 200 g su. Su 0 °C'ye iner; buzun 50 g'ı erir; T_d = 0 °C.
fig, ax = sekil(5.6, 3.8)
for s in ("top", "right"): ax.spines[s].set_visible(False)
t = np.linspace(0, 10, 200); su = np.clip(24 * np.exp(-t / 2.2) - 4, 0, None)
ax.set_xlim(0, 11); ax.set_ylim(-4, 26)
ax.set_yticks([0, 10, 20]); ax.set_xticks([])
ax.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Zaman"); ax.set_ylabel("Sıcaklık (°C)")
ax.plot(t, su, color=MAVI); ax.plot(t, np.zeros_like(t) - 0.35, color=SARI)
ax.text(0.9, 20.5, "su (200 g): 20 °C → 0 °C", color=MAVI, fontsize=11)
ax.text(3.6, -2.9, "buz: sıcaklık hep 0 °C, 50 g'ı erir", color=SARI, fontsize=11)
ax.text(8.0, 2.0, "$T_d$ = 0 °C", color=YESIL, fontsize=12)
kaydet(fig, __file__)
