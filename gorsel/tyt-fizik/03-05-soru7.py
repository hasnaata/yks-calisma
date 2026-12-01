import sys; sys.path.insert(0, "tools")
from cizim import *

# Fs,max = 30 N, Fk = 24 N.
fig, ax = sekil(5.6, 3.8)
ax.set_xlim(0, 48); ax.set_ylim(0, 36)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.plot([0, 30], [0, 30], color=MAVI, lw=2.6)
x = np.linspace(30, 33, 30); ax.plot(x, 24 + 6 * np.exp(-(x - 30) * 1.6), color=MAVI, lw=2.6)
ax.plot([33, 48], [24 + 6 * np.exp(-4.8), 24], color=MAVI, lw=2.6)
ax.plot([0, 30], [30, 30], ":", color=SOLUK, lw=1.2); ax.plot([30, 30], [0, 30], ":", color=SOLUK, lw=1.2)
ax.plot([0, 33], [24, 24], ":", color=SOLUK, lw=1.2)
ax.set_xticks([0, 10, 20, 30, 40]); ax.set_yticks([0, 24, 30])
ax.set_xlabel("Uygulanan kuvvet F (N)"); ax.set_ylabel("Sürtünme kuvveti (N)")
kaydet(fig, __file__)
