import sys; sys.path.insert(0, "tools")
from cizim import *

# Akarsuyun boyuna profili: kaynaktan ağıza eğim azalır; aşağı çığır taban seviyesine yaklaşır.
x = np.linspace(0, 10, 300)
y = 4.6 * np.exp(-x / 2.6)           # iç bükey profil
fig, ax = sekil(6.4, 4.2)
ax.axis("off")
ax.fill_between(x, y, -1.0, color=SARI_ACIK, zorder=1)
ax.fill_between([10, 11.0], -1.0, 0.15, color="#dcebf7", zorder=1)
ax.plot(x, y, color=MAVI, lw=2.6, zorder=3)
ax.plot([-0.2, 11.0], [0.15, 0.15], color=SOLUK, lw=1.2, ls=(0, (5, 3)), zorder=2)
ax.text(5.0, -0.05, "Taban seviyesi (deniz)", ha="center", va="top", fontsize=11, color=SOLUK)
nokta(ax, 0, 4.6, "")
ax.text(0.2, 4.65, "Kaynak", fontsize=12, va="center")
nokta(ax, 10, y[-1], "")
ax.text(10, 0.55, "Ağız", fontsize=12, ha="center", va="bottom")
for xs in (3.4, 6.8):
    ax.plot([xs, xs], [-1.0, 8.9], color=CIZGI, lw=1, ls=(0, (2, 3)), zorder=0)
for xi, ad, not_ in [(1.7, "Yukarı çığır", "Eğim fazla\nDerine aşındırma\nKertik vadi\nşelale"),
                     (5.1, "Orta çığır", "Eğim azalır\nYana aşındırma\nartar"),
                     (8.6, "Aşağı çığır", "Eğim az\nBiriktirme\nMenderes\ndelta")]:
    ax.text(xi, 8.9, ad, fontsize=12, weight="bold", ha="center", va="top")
    ax.text(xi, 8.2, not_, fontsize=11, color=SOLUK, ha="center", va="top", linespacing=1.3)
ax.set_xlim(-0.3, 11.0); ax.set_ylim(-1.0, 9.0)
kaydet(fig, __file__)
