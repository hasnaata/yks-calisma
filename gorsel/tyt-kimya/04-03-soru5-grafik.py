import sys; sys.path.insert(0, "tools")
from cizim import *

# Saf bir katının ısınma eğrisi, bölgeler numaralı, hâl adları yok
fig, ax = sekil(5.6, 3.4)
t = [0, 1, 3, 5, 8, 9]
T = [0, 2, 2, 5, 5, 6.5]
ax.plot(t, T, color=MAVI, lw=2.6)
ax.set_xlim(0, 9.6); ax.set_ylim(-0.3, 8)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xticks([]); ax.set_yticks([])
ax.set_ylabel("Sıcaklık"); ax.set_xlabel("Zaman")
for a, b, no in ((0, 1, "I"), (1, 3, "II"), (3, 5, "III"), (5, 8, "IV"), (8, 9, "V")):
    ax.axvline(b, color=CIZGI, lw=0.9, ls="--")
    ax.text((a + b) / 2, 7.3, no, ha="center", fontsize=12.5, fontweight="bold", color=YAZI)
kaydet(fig, __file__)
