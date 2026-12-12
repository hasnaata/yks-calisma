import sys; sys.path.insert(0, "tools")
from cizim import *

# Müller-Lyer yanılsaması: iki yatay çizgi tam olarak aynı uzunluktadır (4 birim).
fig, ax = sekil(6, 3.4)
ax.axis("off"); ax.set_aspect("equal")
L, k = 4.0, 0.55   # çizgi uzunluğu ve ok kanadı
x0, x1 = 1.0, 1.0 + L

def kanat(x, y, yon):
    # yon=+1 sağa açılan, -1 sola açılan kanat
    ax.plot([x, x + yon * k], [y, y + k], color=MAVI, lw=2.4, solid_capstyle="round")
    ax.plot([x, x + yon * k], [y, y - k], color=MAVI, lw=2.4, solid_capstyle="round")

# Üstteki çizgi: uçlarda içe dönük oklar (kısa görünür)
y1 = 3.0
ax.plot([x0, x1], [y1, y1], color=YAZI, lw=2.6)
kanat(x0, y1, +1); kanat(x1, y1, -1)
# Alttaki çizgi: uçlarda dışa açılan kanatlar (uzun görünür)
y2 = 1.0
ax.plot([x0, x1], [y2, y2], color=YAZI, lw=2.6)
kanat(x0, y2, -1); kanat(x1, y2, +1)

ax.text(x0 - 0.9, y1, "A", ha="center", va="center", fontsize=15, color=YAZI)
ax.text(x0 - 0.9, y2, "B", ha="center", va="center", fontsize=15, color=YAZI)
ax.set_xlim(-0.2, 6.2); ax.set_ylim(0.1, 3.9)
kaydet(fig, __file__)
