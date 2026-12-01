import sys; sys.path.insert(0, "tools")
from cizim import *

# Küp için kesit alanı/hacim oranı (dayanıklılık) ile kenar uzunluğu: ters orantı.
fig, ax = sekil(5.6, 3.8)
a = np.linspace(0.55, 4.3, 200)
ax.plot(a, 1 / a, color=MAVI)
for k in (1, 2, 3, 4):
    nokta(ax, k, 1 / k, "", renk=KIRMIZI)
    ax.plot([k, k], [0, 1 / k], color=CIZGI, lw=1, ls="--"); ax.plot([0, k], [1 / k, 1 / k], color=CIZGI, lw=1, ls="--")
ax.set_xlim(0, 4.6); ax.set_ylim(0, 1.9)
ax.set_xticks([1, 2, 3, 4]); ax.set_yticks([0.25, 0.5, 1])
ax.set_yticklabels(["1/4", "1/2", "1"])
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_xlabel("Kenar uzunluğu (a)"); ax.set_ylabel("Kesit alanı / hacim")
ax.text(1.25, 1.35, "Kenar 2 katına çıkınca\noran yarıya iner", fontsize=12, color=KIRMIZI)
kaydet(fig, __file__)
