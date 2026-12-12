import sys; sys.path.insert(0, "tools")
from cizim import *

# Çizgisel hız: Ekvator'da yaklaşık 1670 km/sa, enlemle cos(enlem) oranında azalır, kutupta 0.
enlemler = [0, 20, 40, 60, 80, 90]
hiz = [round(1670 * np.cos(np.radians(e))) for e in enlemler]
fig, ax = sekil(6, 3.6)
ax.bar(range(len(enlemler)), hiz, width=0.6, color=MAVI, alpha=0.9)
for i, h in enumerate(hiz):
    ax.text(i, h + 30, f"{h:,}".replace(",", "."), ha="center", va="bottom", fontsize=12)
ax.set_xticks(range(len(enlemler))); ax.set_xticklabels([f"{e}°" for e in enlemler])
ax.set_xlabel("Enlem (kuzey ya da güney)"); ax.set_ylabel("km/sa")
ax.set_ylim(0, 1900); ax.set_yticks([])
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.set_title("Çizgisel hız", fontsize=14, color=MAVI, pad=6)
print(hiz)
kaydet(fig, __file__)
