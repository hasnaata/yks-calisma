import sys; sys.path.insert(0, "tools")
from cizim import *

# Devir kuramı: ilahi nurdan insan-ı kâmile, oradan yeniden yaratıcıya dönüş (çember biçiminde döngü)
fig, ax = sekil(5.2, 5.0)
ax.set_xlim(-1.75, 1.75); ax.set_ylim(-1.6, 1.6); ax.set_aspect("equal"); ax.axis("off")
adlar = ["İlahi nur", "Toprak", "Maden", "Bitki", "Hayvan", "İnsan", "İnsan-ı kâmil"]
n = len(adlar); R = 1.2
acilar = [np.pi / 2 - 2 * np.pi * i / n for i in range(n)]
noktalar = [(R * np.cos(a), R * np.sin(a)) for a in acilar]
for i in range(n):
    a1, a2 = acilar[i], acilar[(i + 1) % n]
    b1, b2 = a1 - 0.25, a2 + 0.25
    renk = SARI if i == n - 1 else SOLUK
    ax.annotate("", xy=(R * np.cos(b2), R * np.sin(b2)), xytext=(R * np.cos(b1), R * np.sin(b1)),
                arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.6, connectionstyle="arc3,rad=-0.25"))
for i, ((x, y), ad) in enumerate(zip(noktalar, adlar)):
    if i == 0: yuz, ken, yazi = MAVI, MAVI, "white"
    elif i == n - 1: yuz, ken, yazi = SARI_ACIK, SARI, YAZI
    else: yuz, ken, yazi = MAVI_ACIK, MAVI, YAZI
    ax.text(x, y, ad, ha="center", va="center", fontsize=12, color=yazi,
            bbox=dict(boxstyle="round,pad=0.35", fc=yuz, ec=ken, lw=1.2))
ax.text(0, 0.1, "Devir", ha="center", va="center", fontsize=15, fontweight="bold", color=MAVI)
ax.text(0, -0.18, "iniş ve dönüş", ha="center", va="center", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
