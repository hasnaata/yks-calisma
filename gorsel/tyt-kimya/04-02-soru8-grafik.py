import sys; sys.path.insert(0, "tools")
from cizim import *

# X, Y, Z sıvılarının buhar basıncı - sıcaklık eğrileri (Trouton kuralına göre, eğriler kesişmez)
def P(t, tk):
    return 760 * np.exp(10.58 * (1 - (tk + 273.15) / (t + 273.15)))
fig, ax = sekil(6, 4.2)
t = np.linspace(0, 110, 300)
for ad, tk, renk in [("X", 35, KIRMIZI), ("Y", 65, YESIL), ("Z", 100, MAVI)]:
    p = P(t, tk); m = p <= 1000
    ax.plot(t[m], p[m], color=renk)
    i = np.where(m)[0][-1]
    ax.text(t[i] + 2, min(p[i], 990) - 20, ad, color=renk, fontsize=13, fontweight="bold", va="top")
ax.axhline(760, ls="--", color=SOLUK, lw=1.3)
ax.text(1, 772, "760", color=SOLUK, fontsize=11, va="bottom")
ax.set_xlim(0, 115); ax.set_ylim(0, 1000)
ax.set_xticks([0, 20, 40, 60, 80, 100]); ax.set_yticks([0, 200, 400, 600, 800, 1000])
ax.set_xlabel("Sıcaklık (°C)"); ax.set_ylabel("Buhar basıncı (mmHg)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
kaydet(fig, __file__)
