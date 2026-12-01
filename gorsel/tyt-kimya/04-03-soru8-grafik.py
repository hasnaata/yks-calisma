import sys; sys.path.insert(0, "tools")
from cizim import *

# Saf X maddesinin 1 atm'de soğuma eğrisi: 100 °C gazdan −30 °C katıya
fig, ax = sekil(5.8, 3.8)
t = [0, 1, 3, 5, 7, 8]
T = [100, 60, 60, -10, -10, -30]
ax.plot(t, T, color=MAVI, lw=2.6)
ax.set_xlim(0, 8.6); ax.set_ylim(-45, 115)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_position(("data", -45))
ax.set_yticks([-30, -10, 60, 100]); ax.set_yticklabels(["−30", "−10", "60", "100"])
ax.set_xticks([1, 3, 5, 7, 8]); ax.set_xticklabels(["t₁", "t₂", "t₃", "t₄", "t₅"])
ax.set_ylabel("Sıcaklık (°C)"); ax.set_xlabel("Zaman")
for x, y in ((1, 60), (3, 60), (5, -10), (7, -10)):
    ax.plot([x, x], [-45, y], color=CIZGI, lw=0.9, ls="--")
for y, x in ((60, 1), (-10, 5)):
    ax.plot([0, x], [y, y], color=CIZGI, lw=0.9, ls="--")
kaydet(fig, __file__)
