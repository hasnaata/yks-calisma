import sys; sys.path.insert(0, "tools")
from cizim import *

# Yanma üçgeni: üç kenar = üç koşul
fig, ax = sekil(5.6, 4.4)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-4.6, 4.6); ax.set_ylim(-2.9, 4.4)
A, B, C = (-3, -1.6), (3, -1.6), (0, 3.6)
ax.add_patch(patches.Polygon([A, B, C], closed=True, facecolor=SARI_ACIK, edgecolor="none"))
ax.plot([A[0], C[0]], [A[1], C[1]], color=MAVI, lw=5, solid_capstyle="round")
ax.plot([B[0], C[0]], [B[1], C[1]], color=YESIL, lw=5, solid_capstyle="round")
ax.plot([A[0], B[0]], [A[1], B[1]], color=KIRMIZI, lw=5, solid_capstyle="round")
ax.text(0, 0.45, "YANMA", ha="center", va="center", fontsize=16, fontweight="bold", color=SARI)
ax.text(-2.05, 1.35, "Yanıcı\nmadde", ha="right", va="center", fontsize=12.5, color=MAVI, fontweight="bold")
ax.text(2.05, 1.35, "Oksijen\n(hava)", ha="left", va="center", fontsize=12.5, color=YESIL, fontweight="bold")
ax.text(0, -2.15, "Tutuşma sıcaklığı", ha="center", va="center", fontsize=12.5, color=KIRMIZI, fontweight="bold")
ax.text(0, -2.75, "Bir kenar eksilirse yanma durur.", ha="center", va="center", fontsize=11, color=SOLUK)
kaydet(fig, __file__)
