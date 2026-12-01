import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: üç spot ışığının beyaz bir duvarda oluşturduğu daireler; I, II, III bölgeleri (renkler verilmez).
K, Y, M = "#e02424", "#16a34a", "#2563eb"
fig, ax = sekil(4.6, 4.4)
merkez = {"kırmızı": ((0, 0.7), K), "yeşil": ((-0.75, -0.6), Y), "mavi": ((0.75, -0.6), M)}; R = 1.35
for ad, ((cx, cy), renk) in merkez.items():
    ax.add_patch(patches.Circle((cx, cy), R, fc="none", ec=renk, lw=2.4))
ax.text(0, 2.2, "kırmızı ışık", ha="center", fontsize=11, color=K, fontweight="bold")
ax.text(-1.55, -2.25, "yeşil ışık", ha="center", fontsize=11, color=Y, fontweight="bold")
ax.text(1.55, -2.25, "mavi ışık", ha="center", fontsize=11, color=M, fontweight="bold")
for (px, py), t in (((-0.8, 0.35), "I"), ((0, -1.2), "II"), ((0, -0.12), "III")):
    ax.text(px, py, t, ha="center", va="center", fontsize=15, fontweight="bold", color=YAZI)
ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2.6, 2.6); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
