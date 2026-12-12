import sys; sys.path.insert(0, "tools")
from cizim import *

# İlk dört Haçlı Seferi ve aralarındaki dönüm noktaları (ölçekli zaman şeridi)
fig, ax = sekil(6.5, 3.0)
ax.set_xlim(1088, 1212); ax.set_ylim(-2.3, 1.7); ax.axis("off")
ax.annotate("", xy=(1211, 0), xytext=(1089, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.2))
seferler = [(1096, 1099, "I.", MAVI, MAVI_ACIK), (1147, 1149, "II.", YESIL, YESIL_ACIK),
            (1189, 1192, "III.", SARI, SARI_ACIK), (1202, 1204, "IV.", KIRMIZI, KIRMIZI_ACIK)]
for bas, son, ad, renk, dolgu in seferler:
    ax.add_patch(patches.Rectangle((bas, 0.1), son - bas, 0.55, facecolor=dolgu, edgecolor=renk, lw=1.4))
    ust = ad == "IV."
    ax.text((bas + son) / 2, 1.3 if ust else 0.85, ad, ha="center", va="bottom", fontsize=12, color=renk, fontweight="bold")
    ax.text((bas + son) / 2, 0.85 if ust else -0.15, f"{bas}–{str(son)[2:]}", ha="center", va="bottom" if ust else "top", fontsize=10, color=renk)
olaylar = [(1144, "1144\nZengi Urfa'yı\ngeri aldı", -0.95), (1187, "1187\nHittin, Kudüs\nyeniden alındı", -0.95)]
for yil, yazi_, y in olaylar:
    ax.plot([yil, yil], [-0.05, 0.75], color=YAZI, lw=1.2, ls=(0, (3, 2)))
    ax.text(yil, y + 0.2, yazi_, ha="center", va="top", fontsize=10, color=YAZI)
kaydet(fig, __file__)
