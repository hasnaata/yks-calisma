import sys; sys.path.insert(0, "tools")
from cizim import *

# XY bileşiğinde birleşen X ve Y kütleleri: mX/mY = 3/4 (cevabı yazmaz, yalnızca ızgara ve doğru)
fig, ax = sekil(5.2, 4.0)
x = np.array([0, 12])
ax.plot(x, x * 4 / 3, color=MAVI)
ax.set_xlim(0, 13); ax.set_ylim(0, 17.5)
ax.set_xticks([0, 3, 6, 9, 12]); ax.set_yticks([0, 4, 8, 12, 16])
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.8); ax.set_axisbelow(True)
ax.set_xlabel("X kütlesi (g)"); ax.set_ylabel("Y kütlesi (g)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
