import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda ince kenarlı, sağda kalın kenarlı mercek; f = 2 birim. İnce mercek modeli:
# ışın merceğin orta düzleminde (x = 0) kırılır, yeni eğim = eski eğim − h / f.
fig, eks = plt.subplots(1, 2, figsize=(6.4, 3.2))

def mercek(ax, tur, H=1.6):
    y = np.linspace(-H, H, 80)
    w = 0.32 * (1 - (y / H) ** 2) + 0.03 if tur == "ince" else 0.06 + 0.3 * (y / H) ** 2
    ax.fill(np.r_[w, -w[::-1]], np.r_[y, y[::-1]], color=MAVI_ACIK, ec=MAVI, lw=1.8, zorder=2)

def ok(ax, p, q):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.6, mutation_scale=12), zorder=4)

def isin(ax, h, f, x0=-4.0, x1=4.0, uzanti=False):
    ax.plot([x0, 0], [h, h], color=SARI, lw=1.6, zorder=3); ok(ax, (x0 + 1.0, h), (x0 + 1.4, h))
    m = -h / f; ax.plot([0, x1], [h, h + m * x1], color=SARI, lw=1.6, zorder=3)
    a = x1 - 0.9; ok(ax, (a, h + m * a), (a + 0.4, h + m * (a + 0.4)))
    if uzanti: ax.plot([f, 0], [0, h], color=SARI, lw=1.1, ls=(0, (3, 2)), zorder=3)

for ax, tur, f, x1, baslik in ((eks[0], "ince", 2.0, 4.0, "İnce kenarlı: ışınları toplar"),
                               (eks[1], "kalin", -2.0, 2.8, "Kalın kenarlı: ışınları dağıtır")):
    ax.plot([-4.3, 4.3], [0, 0], color=SOLUK, lw=1, ls=(0, (4, 3)), zorder=1)
    mercek(ax, tur)
    for h in (1.0, 0.5, -0.5, -1.0): isin(ax, h, f, x1=x1, uzanti=(tur == "kalin"))
    for x in (-2, 2):
        nokta(ax, x, 0, "")
        ax.text(x, -0.22, "F", ha="center", va="top", fontsize=12, bbox=dict(facecolor="white", edgecolor="none", pad=0.1), zorder=6)
    ax.text(0.45, 0.12, "O", fontsize=11, va="bottom", color=MAVI, zorder=6, bbox=dict(facecolor="white", edgecolor="none", pad=0.1))
    ax.text(0, -2.3, baslik, ha="center", va="top", fontsize=11.5)
    ax.set_xlim(-4.4, 4.4); ax.set_ylim(-2.9, 2.5); ax.set_aspect("equal"); ax.axis("off")

fig.subplots_adjust(wspace=0.08)
kaydet(fig, __file__)
