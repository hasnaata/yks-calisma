import sys; sys.path.insert(0, "tools")
from cizim import *

# Bir motorun harcadığı enerji ve yaptığı faydalı iş, zamana göre.
fig, ax = sekil(5.2, 3.8)
t = np.array([0, 4])
ax.plot(t, [0, 1200], color=MAVI); ax.plot(t, [0, 900], color=YESIL)
ax.text(2.3, 820, "Harcanan enerji", color=MAVI, fontsize=11, ha="right")
ax.text(2.6, 480, "Faydalı iş", color=YESIL, fontsize=11, ha="left")
for e in (900, 1200): ax.plot([0, 4], [e, e], ls=":", color=SOLUK, lw=1)
ax.plot([4, 4], [0, 1200], ls=":", color=SOLUK, lw=1)
ax.set_xlim(0, 4.6); ax.set_ylim(0, 1350)
ax.set_xticks([0, 1, 2, 3, 4]); ax.set_yticks([0, 300, 600, 900, 1200])
ax.set_xlabel("Zaman (s)"); ax.set_ylabel("Enerji (J)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
kaydet(fig, __file__)
