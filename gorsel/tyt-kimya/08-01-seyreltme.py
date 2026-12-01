import sys; sys.path.insert(0, "tools")
from cizim import *

# 25 °C'de pH'si 2 olan asit ve pH'si 12 olan baz çözeltisine su eklenmesi.
# Kuvvetli asit/baz için [H+] = (C + sqrt(C^2 + 4Kw)) / 2; seyreltme oranı yatay eksende (logaritmik, sayısız).
Kw = 1e-14
d = np.linspace(0, 7.5, 400)          # log10(seyreltme oranı)
C = 1e-2 * 10 ** (-d)
h = (C + np.sqrt(C ** 2 + 4 * Kw)) / 2
ph_asit = -np.log10(h)
ph_baz = 14 - ph_asit

fig, ax = sekil(6, 4)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.axhline(7, color=SOLUK, ls="--", lw=1.2)
ax.plot(d, ph_asit, color=KIRMIZI)
ax.plot(d, ph_baz, color=MAVI)
ax.text(2.6, 2.0, "asit (başta pH = 2)", color=KIRMIZI, fontsize=12, va="center")
ax.text(2.6, 12.0, "baz (başta pH = 12)", color=MAVI, fontsize=12, va="center")
ax.text(7.45, 7.35, "pH = 7 (nötr)", color=SOLUK, fontsize=11.5, ha="right", va="bottom")
ax.set_xlim(0, 7.6); ax.set_ylim(0, 14)
ax.set_yticks([0, 2, 4, 7, 10, 12, 14])
ax.set_xticks([])
ax.set_ylabel("pH")
ax.set_xlabel("eklenen su miktarı  →")
kaydet(fig, __file__)
