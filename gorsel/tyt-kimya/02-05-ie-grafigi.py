import sys; sys.path.insert(0, "tools")
from cizim import *

# İlk 20 elementin birinci iyonlaşma enerjileri (kJ/mol, yuvarlatılmış ölçüm değerleri)
ie = {"H": 1312, "He": 2372, "Li": 520, "Be": 900, "B": 801, "C": 1086, "N": 1402, "O": 1314, "F": 1681, "Ne": 2081,
      "Na": 496, "Mg": 738, "Al": 578, "Si": 787, "P": 1012, "S": 1000, "Cl": 1251, "Ar": 1521, "K": 419, "Ca": 590}
ad = list(ie); deger = list(ie.values()); z = np.arange(1, 21)
fig, ax = sekil(6.4, 4.0)
ax.plot(z, deger, "-", color=CIZGI, lw=1.6, zorder=2)
soy = {"He", "Ne", "Ar"}; alkali = {"Li", "Na", "K"}; istisna = {"B", "O", "Al", "S"}
for x, a, d in zip(z, ad, deger):
    renk = KIRMIZI if a in soy else MAVI if a in alkali else SARI if a in istisna else SOLUK
    ax.plot(x, d, "o", color=renk, markersize=7 if renk != SOLUK else 5, zorder=4)
    if a in soy | alkali | istisna:
        dy = 70 if a not in alkali else -80
        ax.text(x, d + dy, a, ha="center", va="bottom" if dy > 0 else "top", fontsize=10.5, color=renk, fontweight="bold")
ax.set_xlim(0, 21); ax.set_ylim(0, 2650)
ax.set_xticks([1, 5, 10, 15, 20])
ax.set_xlabel("Atom numarası")
ax.set_ylabel("1. iyonlaşma enerjisi (kJ/mol)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, axis="y", color=CIZGI, lw=0.6, alpha=0.7); ax.set_axisbelow(True)
for x0 in (2.5, 10.5, 18.5):
    ax.axvline(x0, color=CIZGI, lw=0.8, ls="--", zorder=1)
for x, metin in ((6.5, "2. periyot"), (14.5, "3. periyot")):
    ax.text(x, 2560, metin, ha="center", va="top", fontsize=10, color=SOLUK)
kaydet(fig, __file__)
