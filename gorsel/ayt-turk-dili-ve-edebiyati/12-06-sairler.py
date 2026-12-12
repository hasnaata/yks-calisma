import sys; sys.path.insert(0, "tools")
from cizim import *

# Dinî değerleri ve metafizik anlayışı öne çıkaran şairlerin yaşam çizgileri (ölçekli)
sairler = [("Asaf Halet Çelebi", 1907, 1958), ("Nuri Pakdil", 1934, 2019), ("Erdem Bayazıt", 1939, 2009),
           ("Cahit Zarifoğlu", 1940, 1987), ("Ebubekir Eroğlu", 1950, 2002)]
fig, ax = sekil(6.4, 3.4)
for i, (ad, d, o) in enumerate(sairler):
    y = len(sairler) - i
    ax.add_patch(patches.FancyBboxPatch((d, y - 0.22), o - d, 0.44, boxstyle="round,pad=0,rounding_size=0.15",
                                        color=MAVI if i else SARI, lw=0))
    ax.text(d - 2, y, ad, ha="right", va="center", fontsize=11)
    ax.text(d + 1.5, y, f"{d}–{o}", ha="left", va="center", fontsize=9.5, color="white")
ax.set_xlim(1870, 2025); ax.set_ylim(0.4, len(sairler) + 0.6)
ax.set_yticks([]); ax.set_xticks([1910, 1930, 1950, 1970, 1990, 2010])
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.grid(axis="x", color=CIZGI, linewidth=0.6); ax.set_axisbelow(True)
kaydet(fig, __file__)
