import sys; sys.path.insert(0, "tools")
from cizim import *

# İki su molekülü: molekül içi O–H kovalent bağ (güçlü) ve moleküller arası hidrojen bağı (zayıf)
fig, ax = sekil(6.2, 4.4)
ax.set_xlim(0, 10); ax.set_ylim(0.2, 7.2); ax.set_aspect("equal"); ax.axis("off")

def atom(x, y, ad, r, yuz, kenar):
    ax.add_patch(patches.Circle((x, y), r, facecolor=yuz, edgecolor=kenar, lw=1.6, zorder=4))
    ax.text(x, y, ad, ha="center", va="center", fontsize=14, fontweight="bold", color=kenar, zorder=5)

def bag(p, q):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=YAZI, lw=3.2, zorder=3)

# 1. molekül (solda)
O1, H1a, H1b = (2.3, 3.6), (1.5, 2.6), (3.75, 3.6)
# 2. molekül (sağda); H1b ... O2 hidrojen bağı
O2, H2a, H2b = (6.4, 3.6), (7.2, 4.6), (7.2, 2.6)
for p, q in ((O1, H1a), (O1, H1b), (O2, H2a), (O2, H2b)): bag(p, q)
ax.plot([H1b[0] + 0.4, O2[0] - 0.55], [3.6, 3.6], color=MAVI, lw=2.4, ls=(0, (2, 2)), zorder=2)
for (x, y) in (O1, O2): atom(x, y, "O", 0.55, KIRMIZI_ACIK, KIRMIZI)
for (x, y) in (H1a, H1b, H2a, H2b): atom(x, y, "H", 0.38, "white", MAVI)

# Etiketler
ax.annotate("O–H kovalent bağ\n(molekül içi, güçlü)", xy=(3.05, 3.6), xytext=(1.2, 6.2), ha="left", fontsize=12, color=YAZI,
            arrowprops=dict(arrowstyle="-|>", color=YAZI, lw=1.3))
ax.annotate("Hidrojen bağı\n(moleküller arası, zayıf)", xy=(5.05, 3.6), xytext=(5.6, 6.2), ha="left", fontsize=12, color=MAVI,
            arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.3))
ax.text(5.0, 1.25, "Kaynama: yalnızca zayıf etkileşimler kopar → fiziksel", ha="center", fontsize=11.5, color=YESIL)
ax.text(5.0, 0.55, "Elektroliz: O–H bağları da kopar → kimyasal", ha="center", fontsize=11.5, color=KIRMIZI)
kaydet(fig, __file__)
