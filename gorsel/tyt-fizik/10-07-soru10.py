import sys; sys.path.insert(0, "tools")
from cizim import *

# X ortamından havaya geçen ışık: kırılma açısı – gelme açısı. sin 37° = 0,6 kabulüyle n = 5/3.
# Eğri: sin r = n · sin i, n = 1 / sin 37°; i = 37°'de r = 90°.
s37 = np.sin(np.radians(37)); n = 1 / s37
i = np.linspace(0, 37, 300)
r = np.degrees(np.arcsin(np.clip(n * np.sin(np.radians(i)), 0, 1)))
fig, ax = sekil(5.2, 3.8)
ax.plot(i, r, color=MAVI, lw=2.4)
ax.plot([37, 37], [0, 90], color=SOLUK, lw=1, ls="--"); ax.plot([0, 37], [90, 90], color=SOLUK, lw=1, ls="--")
ax.plot(37, 90, "o", color=MAVI, markersize=7)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlim(0, 50); ax.set_ylim(0, 100)
ax.set_xticks([0, 37]); ax.set_xticklabels(["0", "37°"])
ax.set_yticks([0, 90]); ax.set_yticklabels(["0", "90°"])
ax.set_xlabel("Gelme açısı (X ortamında)", fontsize=12)
ax.set_ylabel("Kırılma açısı (havada)", fontsize=12)
kaydet(fig, __file__)
