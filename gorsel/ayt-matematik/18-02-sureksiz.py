import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç fonksiyon, x = a (a = 2) noktasında sürekli değil: sıçrama, delik (f(a) başka yerde), bir tarafta sonsuza gidiş.
fig, axs = plt.subplots(1, 3, figsize=(6.5, 2.6))
basliklar = ["sıçrama", "f(a) ≠ limit", "limit yok (sonsuz)"]
for ax, b in zip(axs, basliklar):
    ax.set_xlim(-0.3, 4); ax.set_ylim(-0.5, 4.2)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.spines["left"].set_position("zero"); ax.spines["bottom"].set_position("zero")
    ax.plot(1, 0, ">", color=SOLUK, transform=ax.get_yaxis_transform(), clip_on=False, markersize=5)
    ax.plot(0, 1, "^", color=SOLUK, transform=ax.get_xaxis_transform(), clip_on=False, markersize=5)
    ax.set_xticks([2]); ax.set_xticklabels(["a"]); ax.set_yticks([])
    ax.axvline(2, color=CIZGI, lw=1, ls=":")
    ax.set_title(b, fontsize=12, color=KIRMIZI)
    ax.text(3.95, 0.15, "x", fontsize=11, ha="right", color=SOLUK)
# 1: sıçrama
ax = axs[0]
x1 = np.linspace(0.2, 2, 50); ax.plot(x1, 0.5 * x1 + 1, color=MAVI)
x2 = np.linspace(2, 3.8, 50); ax.plot(x2, 0.4 * (x2 - 2) + 3, color=MAVI)
nokta(ax, 2, 2, renk=MAVI, dolu=False); nokta(ax, 2, 3, renk=MAVI)
# 2: delik, f(a) yukarıda
ax = axs[1]
x = np.linspace(0.2, 3.8, 100); ax.plot(x, 0.25 * (x - 2)**2 + 1.2, color=MAVI)
nokta(ax, 2, 1.2, renk=MAVI, dolu=False); nokta(ax, 2, 3.2, renk=MAVI)
# 3: sağda sonsuza gidiş, f(a) tanımlı
ax = axs[2]
x1 = np.linspace(0.2, 2, 50); ax.plot(x1, 0.4 * x1 + 0.6, color=MAVI)
x2 = np.linspace(2.24, 3.8, 80); ax.plot(x2, 0.9 / (x2 - 2), color=MAVI)
nokta(ax, 2, 1.4, renk=MAVI)
fig.tight_layout()
kaydet(fig, __file__)
