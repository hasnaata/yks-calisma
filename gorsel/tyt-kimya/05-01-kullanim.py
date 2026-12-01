import sys; sys.path.insert(0, "tools")
from cizim import *

# Dünya'da tatlı suyun kullanım alanları (yaklaşık)
fig, ax = sekil(6, 2.6)
alan = ["Evsel", "Sanayi", "Tarım"]
pay = [8, 22, 70]
renk = [MAVI, SARI, YESIL]
ax.barh(alan, pay, color=renk, height=0.6)
for i, p in enumerate(pay):
    ax.text(p + 1.2, i, f"~%{p}", va="center", fontsize=13, color=YAZI)
ax.set_xlim(0, 85)
ax.set_xlabel("Kullanılan tatlı suyun payı (%)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.tick_params(axis="y", length=0, labelsize=13, labelcolor=YAZI)
kaydet(fig, __file__)
