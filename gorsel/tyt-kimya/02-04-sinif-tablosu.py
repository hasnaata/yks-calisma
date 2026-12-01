import sys; sys.path.insert(0, "tools")
from cizim import *

# İlk 6 periyodun A grupları: metal / ametal / yarı metal / soy gaz. B grupları tek sütun.
fig, ax = sekil(6.4, 5.6)
ax.set_xlim(-0.8, 9.2); ax.set_ylim(-8.6, 1.0); ax.set_aspect("equal"); ax.axis("off")

M, A, Y, S = "M", "A", "Y", "S"
renk = {M: (MAVI_ACIK, MAVI), A: (YESIL_ACIK, YESIL), Y: (SARI_ACIK, SARI), S: (KIRMIZI_ACIK, KIRMIZI)}
# sütun sırası: 1A 2A [B] 3A 4A 5A 6A 7A 8A
satirlar = {
    1: {0: ("H", A), 8: ("He", S)},
    2: dict(enumerate([("Li", M), ("Be", M), None, ("B", Y), ("C", A), ("N", A), ("O", A), ("F", A), ("Ne", S)])),
    3: dict(enumerate([("Na", M), ("Mg", M), None, ("Al", M), ("Si", Y), ("P", A), ("S", A), ("Cl", A), ("Ar", S)])),
    4: dict(enumerate([("K", M), ("Ca", M), None, ("Ga", M), ("Ge", Y), ("As", Y), ("Se", A), ("Br", A), ("Kr", S)])),
    5: dict(enumerate([("Rb", M), ("Sr", M), None, ("In", M), ("Sn", M), ("Sb", Y), ("Te", Y), ("I", A), ("Xe", S)])),
    6: dict(enumerate([("Cs", M), ("Ba", M), None, ("Tl", M), ("Pb", M), ("Bi", M), ("Po", Y), ("At", Y), ("Rn", S)])),
}
xs = [0, 1, None, 3, 4, 5, 6, 7, 8]
for p, sat in satirlar.items():
    for i, v in sat.items():
        if v is None: continue
        sembol, t = v
        x = xs[i]; y = -p
        d, k = renk[t]
        ax.add_patch(patches.Rectangle((x, y), 0.94, 0.94, facecolor=d, edgecolor=k, lw=1))
        ax.text(x + 0.47, y + 0.45, sembol, ha="center", va="center", fontsize=12.5, fontweight="bold", color=YAZI)
# B grupları sütunu (4-6. periyot)
ax.add_patch(patches.Rectangle((2, -6), 0.94, 2.94, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1, hatch="///", alpha=0.9))
ax.text(2.47, -4.55, "B grupları", rotation=90, ha="center", va="center", fontsize=10, fontweight="bold", color=MAVI,
        bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
# başlıklar
for i, h in enumerate(["1A", "2A", "", "3A", "4A", "5A", "6A", "7A", "8A"]):
    if not h: continue
    y = 0.05 if i in (0, 8) else -0.95
    ax.text(xs[i] + 0.47, y, h, ha="center", va="bottom", fontsize=10.5, fontweight="bold", color=SOLUK)
for p in range(1, 7):
    ax.text(-0.35, -p + 0.47, str(p), ha="center", va="center", fontsize=10.5, color=SOLUK)
# açıklama
for j, (t, ad) in enumerate(((M, "Metal"), (A, "Ametal"), (Y, "Yarı metal"), (S, "Soy gaz"))):
    x = 0.0 + j * 2.3; y = -7.6
    d, k = renk[t]
    ax.add_patch(patches.Rectangle((x, y), 0.6, 0.6, facecolor=d, edgecolor=k, lw=1))
    ax.text(x + 0.8, y + 0.3, ad, ha="left", va="center", fontsize=11.5, color=YAZI)
kaydet(fig, __file__)
