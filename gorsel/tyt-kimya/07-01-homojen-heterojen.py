import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç kap: tuzlu su (homojen), zeytinyağı–su (heterojen, iki faz), çamurlu su (heterojen, dibe çöker)
fig, ax = sekil(6.4, 3.6)
ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(0, 15); ax.set_ylim(-2.6, 5.6)
rng = np.random.default_rng(7)
def kap(x0, dolu=4.0):
    ax.plot([x0, x0, x0 + 4, x0 + 4], [4.8, 0, 0, 4.8], color=SOLUK, lw=2)
    return x0
# 1) tuzlu su: düzgün dağılmış iyonlar
x0 = kap(0.5)
ax.add_patch(patches.Rectangle((x0, 0), 4, 4.0, fc=MAVI_ACIK, ec="none"))
for i in range(5):
    for j in range(5):
        x = x0 + 0.45 + i * 0.78 + (0.39 if j % 2 else 0); y = 0.45 + j * 0.75
        if x > x0 + 3.7: continue
        if (i + j) % 2: ax.add_patch(patches.Circle((x, y), 0.15, fc=MAVI, ec="none"))
        else: ax.add_patch(patches.Circle((x, y), 0.22, fc=YESIL_ACIK, ec=YESIL, lw=1))
# 2) zeytinyağı–su: iki katman
x0 = kap(5.5)
ax.add_patch(patches.Rectangle((x0, 0), 4, 2.4, fc=MAVI_ACIK, ec="none"))
ax.add_patch(patches.Rectangle((x0, 2.4), 4, 1.6, fc=SARI_ACIK, ec="none"))
ax.plot([x0, x0 + 4], [2.4, 2.4], color=SARI, lw=1.6)
ax.text(x0 + 2, 3.2, "yağ", ha="center", va="center", fontsize=12, color=SARI)
ax.text(x0 + 2, 1.2, "su", ha="center", va="center", fontsize=12, color=MAVI)
# 3) çamurlu su: dipte tortu, arada asılı iri tanecikler
x0 = kap(10.5)
ax.add_patch(patches.Rectangle((x0, 0), 4, 4.0, fc="#efe6d6", ec="none"))
for _ in range(70):
    x = x0 + 0.2 + rng.random() * 3.6; y = 0.12 + rng.random() * 0.55
    ax.add_patch(patches.Circle((x, y), 0.13, fc=SARI, ec="none"))
for _ in range(9):
    x = x0 + 0.3 + rng.random() * 3.4; y = 1.2 + rng.random() * 2.5
    ax.add_patch(patches.Circle((x, y), 0.13, fc=SARI, ec="none"))
for xc, ad in ((2.5, "Tuzlu su"), (7.5, "Zeytinyağı–su"), (12.5, "Çamurlu su")):
    ax.text(xc, -0.6, ad, ha="center", va="top", fontsize=12.5, fontweight="bold")
ax.text(2.5, -1.45, "homojen: tek faz", ha="center", va="top", fontsize=11.5, color=MAVI)
ax.text(7.5, -1.45, "heterojen: iki faz", ha="center", va="top", fontsize=11.5, color=KIRMIZI)
ax.text(12.5, -1.45, "heterojen: çöker", ha="center", va="top", fontsize=11.5, color=KIRMIZI)
kaydet(fig, __file__)
