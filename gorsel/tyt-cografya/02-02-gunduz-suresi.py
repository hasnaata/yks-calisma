import sys; sys.path.insert(0, "tools")
from cizim import *

# Gündüz süresi (geometrik, kırılma hesaba katılmadan): cos H = -tan(enlem)·tan(sapma); süre = 2H/15 saat.
gun = np.arange(1, 366)
sapma = 23.45 * np.sin(np.radians(360 * (gun - 80) / 365))
def sure(enlem):
    c = -np.tan(np.radians(enlem)) * np.tan(np.radians(sapma))
    return 2 * np.degrees(np.arccos(np.clip(c, -1, 1))) / 15
fig, ax = sekil(6.2, 3.8)
for enlem, renk, ad in ((60, MAVI, "60° K"), (40, YESIL, "40° K (Türkiye)"), (0, KIRMIZI, "Ekvator")):
    s = sure(enlem); ax.plot(gun, s, color=renk, lw=2.2)
    ax.text(368, s[-1], ad, color=renk, fontsize=11, va="center", ha="left")
    print(enlem, round(s.max(), 2), round(s.min(), 2))
for g, ad in ((80, "21 Mart"), (172, "21 Haziran"), (266, "23 Eylül"), (355, "21 Aralık")):
    ax.axvline(g, color=CIZGI, lw=1, zorder=0)
    ax.text(g, 24.6, ad, ha="center", va="bottom", fontsize=10, color=SOLUK)
ax.axhline(12, color=SOLUK, lw=0.8, ls=(0, (4, 3)), zorder=0)
ax.set_xlim(1, 365); ax.set_ylim(0, 24.5)
ax.set_yticks([0, 6, 12, 18, 24]); ax.set_ylabel("Gündüz (saat)")
ax.set_xticks([1, 91, 182, 274]); ax.set_xticklabels(["Ocak", "Nisan", "Temmuz", "Ekim"])
for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
kaydet(fig, __file__)
