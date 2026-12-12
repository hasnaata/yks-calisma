import sys; sys.path.insert(0, "tools")
from cizim import *

# Sıcaklık (°C), saat 0–12: (0, 2), (4, −2), (7, −1), (9, 3), (12, 5).
# Sıfırın altı: t = 2'den t = 7,5'e, 5,5 saat.
fig, ax = sekil(5.8, 3.8)
eksenler(ax, x=(0, 13.2), y=(-3, 6))
ax.set_xticks(range(1, 13)); ax.set_yticks(range(-2, 6))
ax.set_xticklabels([]); ax.set_yticklabels(["−2", "−1", "", "", "2", "3", "", "5"])
P = [(0, 2), (4, -2), (7, -1), (9, 3), (12, 5)]
for t in list(ax.texts): t.remove()  # x, y harfleri yerine birim adları yazılır
# Saat etiketleri eksenin üstünde: altta 7'nin yanından grafik geçiyor.
for h in (4, 7, 9, 12): ax.text(h, 0.25, str(h), ha="center", va="bottom", fontsize=13, color=SOLUK)
ax.plot(*zip(*P), color=KIRMIZI)
for px, py in P: nokta(ax, px, py, renk=KIRMIZI)
ax.text(13.1, -0.35, "saat", ha="right", va="top", fontsize=12, color=SOLUK)
ax.text(0.3, 5.6, "sıcaklık (°C)", fontsize=12, color=SOLUK)
kaydet(fig, __file__)
