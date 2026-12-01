import sys; sys.path.insert(0, "tools")
from cizim import *

# Periyodik sistemin iskeleti: 7 periyot, 18 grup, A ve B blokları, lantanit/aktinit sıraları.
# İlk 20 elementin sembolü yazılır; geri kalan hücreler boş kalır.
fig, ax = sekil(6.4, 4.6)
ax.set_xlim(-0.9, 18.1); ax.set_ylim(-10.2, 1.0); ax.set_aspect("equal"); ax.axis("off")

ilk20 = {1: "H", 2: "He", 3: "Li", 4: "Be", 5: "B", 6: "C", 7: "N", 8: "O", 9: "F", 10: "Ne",
         11: "Na", 12: "Mg", 13: "Al", 14: "Si", 15: "P", 16: "S", 17: "Cl", 18: "Ar", 19: "K", 20: "Ca"}

def hucre(sutun, satir, renk, kenar, yazi=None, z=None):
    x, y = sutun - 1, -satir
    ax.add_patch(patches.Rectangle((x, y), 0.94, 0.94, facecolor=renk, edgecolor=kenar, lw=0.7))
    if yazi:
        ax.text(x + 0.47, y + 0.40, yazi, ha="center", va="center", fontsize=8.5, fontweight="bold", color=YAZI)

# hangi sütunlar hangi periyotta var
z = 1
for p in range(1, 8):
    if p == 1: sutunlar = [1, 18]
    elif p <= 3: sutunlar = [1, 2] + list(range(13, 19))
    else: sutunlar = list(range(1, 19))
    for s in sutunlar:
        A = s <= 2 or s >= 13
        renk, kenar = (MAVI_ACIK, MAVI) if A else (SARI_ACIK, SARI)
        hucre(s, p, renk, kenar, ilk20.get(z) if z <= 20 else None)
        z += 1

# lantanit ve aktinit sıraları (14'er hücre)
for i, (satir, ad) in enumerate(((8.4, "Lantanitler"), (9.4, "Aktinitler"))):
    for s in range(4, 18):
        x, y = s - 1, -satir
        ax.add_patch(patches.Rectangle((x, y), 0.94, 0.94, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=0.7))
    ax.text(2.8, -satir + 0.47, ad, ha="right", va="center", fontsize=9.5, color=YESIL)
# 6. ve 7. periyotta 2. ile 3. sütun arasına girecek 14'er element
for satir in (6, 7):
    ax.plot(1.97, -satir + 0.47, marker="o", markersize=5, color=YESIL, zorder=5)
ax.annotate("", xy=(2.95, -8.43), xytext=(1.97, -6.6), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=1.2))

# periyot numaraları
for p in range(1, 8):
    ax.text(-0.35, -p + 0.47, str(p), ha="center", va="center", fontsize=10, color=SOLUK)

# grup başlıkları: A grupları iki adla (harf / IUPAC)
A = {1: ("1A", "1"), 2: ("2A", "2"), 13: ("3A", "13"), 14: ("4A", "14"), 15: ("5A", "15"),
     16: ("6A", "16"), 17: ("7A", "17"), 18: ("8A", "18")}
for s, (harf, no) in A.items():
    y = 0.0 if s in (1, 18) else -1.0
    ax.text(s - 0.53, y + 0.42, harf, ha="center", va="bottom", fontsize=9, fontweight="bold", color=MAVI)
    ax.text(s - 0.53, y + 0.03, no, ha="center", va="bottom", fontsize=8.5, color=SOLUK)
ax.text(7.5, -1.5, "B grupları", ha="center", va="center", fontsize=10, fontweight="bold", color=SARI)
ax.text(7.5, -2.2, "(3–12. gruplar)", ha="center", va="center", fontsize=9, color=SARI)

kaydet(fig, __file__)
