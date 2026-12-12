import sys; sys.path.insert(0, "tools")
from cizim import *

# Üstte 3'e soldan (x → 3⁻), altta 3'e sağdan (x → 3⁺) yaklaşım. 3 içi boş: x bu değeri almaz.
fig, (ust, alt) = plt.subplots(2, 1, figsize=(6, 2.9))
sayi_dogrusu(ust, 2, 3, [2, 2.5, 2.8, 3])
for t in (2.5, 2.8, 2.9, 2.97): nokta(ust, t, 0, renk=KIRMIZI)
nokta(ust, 3, 0, renk=YAZI, dolu=False)
ust.annotate("", xy=(2.96, 0.45), xytext=(2.62, 0.45), arrowprops=dict(arrowstyle="->", color=KIRMIZI, lw=2))
ust.text(2.57, 0.45, "x → 3⁻ (soldan)", color=KIRMIZI, va="center", ha="right", fontsize=13)
sayi_dogrusu(alt, 3, 4, [3, 3.2, 3.5, 4])
for t in (3.03, 3.1, 3.2, 3.5): nokta(alt, t, 0, renk=MAVI)
nokta(alt, 3, 0, renk=YAZI, dolu=False)
alt.annotate("", xy=(3.04, 0.45), xytext=(3.38, 0.45), arrowprops=dict(arrowstyle="->", color=MAVI, lw=2))
alt.text(3.43, 0.45, "x → 3⁺ (sağdan)", color=MAVI, va="center", fontsize=13)
fig.subplots_adjust(hspace=0.25)
kaydet(fig, __file__)
