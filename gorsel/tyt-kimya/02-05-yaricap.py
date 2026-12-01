import sys; sys.path.insert(0, "tools")
from cizim import *

# Atom yarıçapı: 1A grubunda yukarıdan aşağı ve 3. periyotta soldan sağa.
# Daireler kovalent yarıçaplarla (pm) orantılıdır: Li 128, Na 166, K 203, Mg 141, Al 121, Si 111, P 107, S 105, Cl 102.
fig, ax = sekil(6.4, 4.4)
ax.set_aspect("equal"); ax.axis("off")
olcek = 1 / 260          # 1 hücre = 260 pm genişlik
hucre = 1.0
grup = [("Li", 128, 2), ("Na", 166, 3), ("K", 203, 4)]
periyot = [("Mg", 141), ("Al", 121), ("Si", 111), ("P", 107), ("S", 105), ("Cl", 102)]

def atom(x, y, ad, r, renk, dolgu):
    R = r * olcek
    ax.add_patch(patches.Circle((x, y), R, facecolor=dolgu, edgecolor=renk, lw=1.4))
    ax.text(x, y, ad, ha="center", va="center", fontsize=11, fontweight="bold", color=YAZI)

# 1A sütunu (x = 0), satırlar periyotlara göre
for ad, r, p in grup:
    renk, dolgu = (MAVI, MAVI_ACIK)
    atom(0, -(p - 2) * 1.75, ad, r, renk, dolgu)
# 3. periyot satırı (y = -1,75), Na'dan sonra
for i, (ad, r) in enumerate(periyot, start=1):
    atom(i * 1.03 + 0.3, -1.75, ad, r, YESIL, YESIL_ACIK)

# oklar
ax.annotate("", xy=(-1.05, -4.0), xytext=(-1.05, 0.4), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2))
ax.text(-1.3, -1.8, "Grupta aşağı: büyür", rotation=90, ha="center", va="center", fontsize=11, color=MAVI, fontweight="bold")
ax.annotate("", xy=(6.6, -0.75), xytext=(0.9, -0.75), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=2))
ax.text(3.75, -0.5, "Periyotta sağa: küçülür", ha="center", va="bottom", fontsize=11, color=YESIL, fontweight="bold")
ax.text(0, -4.6, "1A grubu", ha="center", va="center", fontsize=10, color=SOLUK)
ax.text(3.7, -2.6, "3. periyot", ha="center", va="top", fontsize=10, color=SOLUK)
ax.set_xlim(-1.6, 6.9); ax.set_ylim(-4.9, 0.9)
kaydet(fig, __file__)
