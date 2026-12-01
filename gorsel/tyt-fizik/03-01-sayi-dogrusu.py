import sys; sys.path.insert(0, "tools")
from cizim import *

# Bir öğrenci 0'dan +6 m'ye yürüyor, sonra +2 m'ye geri dönüyor.
fig, ax = sekil(6, 2.4)
ax.set_xlim(-1.2, 8.2); ax.set_ylim(-1.3, 1.9); ax.axis("off")
ax.annotate("", xy=(8.0, 0), xytext=(-1.0, 0), arrowprops=dict(arrowstyle="->", color=SOLUK, lw=1.4))
ax.text(8.05, -0.05, "x (m)", va="center", fontsize=12, color=SOLUK)
for t in range(0, 8):
    ax.plot([t, t], [-0.08, 0.08], color=SOLUK, lw=1.2)
    ax.text(t, -0.3, str(t), ha="center", va="top", fontsize=12)
nokta(ax, 0, 0, ""); ax.text(0, 0.22, "ilk", ha="center", fontsize=12)
nokta(ax, 2, 0, "", renk=KIRMIZI); ax.text(2, 0.22, "son", ha="center", fontsize=12, color=KIRMIZI)
# gidiş ve dönüş yolları
ax.annotate("", xy=(6, 1.3), xytext=(0, 1.3), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=2))
ax.text(3, 1.45, "gidiş: 6 m", ha="center", color=MAVI, fontsize=12)
ax.annotate("", xy=(2, 0.75), xytext=(6, 0.75), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2))
ax.text(4.6, 0.88, "dönüş: 4 m", ha="center", color=SARI, fontsize=12)
ax.plot([6, 6], [0.75, 1.3], color=CIZGI, lw=1, ls=":")
# yer değiştirme
ax.annotate("", xy=(2, -0.95), xytext=(0, -0.95), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.4))
ax.text(2.2, -0.95, "yer değiştirme: +2 m", va="center", color=KIRMIZI, fontsize=12)
kaydet(fig, __file__)
