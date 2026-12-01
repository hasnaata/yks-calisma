import sys; sys.path.insert(0, "tools")
from cizim import *

# 0,2 mol HCl içeren 1 L çözeltiye NaOH eklenmesi (hacim değişimi ihmal). pH gerçekten hesaplanır.
a, Kw = 0.2, 1e-14
x = np.linspace(0, 0.4, 2001)
d = a - x
H = (d + np.sqrt(d**2 + 4 * Kw)) / 2
pH = -np.log10(H)

fig, ax = sekil(6, 3.8)
ax.axhspan(0, 7, color=KIRMIZI_ACIK, zorder=0); ax.axhspan(7, 14, color=MAVI_ACIK, zorder=0)
ax.plot(x, pH, color=YAZI, lw=2.4, zorder=3)
ax.axhline(7, color=SOLUK, ls="--", lw=1.2)
ax.plot([a], [7], "o", color=YESIL, markersize=8, zorder=5)
ax.annotate("nötr: $n_{H^+}=n_{OH^-}$", xy=(a, 7), xytext=(0.215, 4.2), fontsize=12, color=YESIL,
            arrowprops=dict(arrowstyle="-", color=YESIL, lw=1.2))
ax.text(0.03, 2.6, "asit fazla\n(asidik)", fontsize=12, color=KIRMIZI)
ax.text(0.3, 10.2, "baz fazla\n(bazik)", fontsize=12, color=MAVI)
ax.set_xlim(0, 0.4); ax.set_ylim(0, 14)
ax.set_xticks([0, 0.1, 0.2, 0.3, 0.4]); ax.set_xticklabels(["0", "0,1", "0,2", "0,3", "0,4"])
ax.set_yticks([0, 7, 14])
ax.set_xlabel("Eklenen NaOH (mol)"); ax.set_ylabel("pH")
for s in ("top", "right"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
