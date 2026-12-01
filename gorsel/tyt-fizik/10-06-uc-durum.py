import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç durum: dik gelen ışın kırılmaz; az kırıcıdan çok kırıcıya normale yaklaşır; çok kırıcıdan az kırıcıya uzaklaşır.
# Sayılar: n = 1 ile n = 1,5 arası, açı 40° ↔ 25,4°.
fig, axs = plt.subplots(1, 3, figsize=(6.4, 3.3))
a, b = np.radians(40), np.arcsin(np.sin(np.radians(40)) / 1.5)
basliklar = ["dik gelir:\nkırılmaz", "n₁ < n₂:\nnormale yaklaşır", "n₁ > n₂:\nnormalden uzaklaşır"]
for k, ax in enumerate(axs):
    ax.set_aspect("equal"); ax.axis("off")
    ust_koyu = (k == 2)
    ax.fill_between([-1.3, 1.3], 0, 1.8, color=MAVI_ACIK if ust_koyu else "none")
    ax.fill_between([-1.3, 1.3], -1.8, 0, color="none" if ust_koyu else MAVI_ACIK)
    ax.plot([-1.3, 1.3], [0, 0], color=MAVI, lw=1.8)
    ax.plot([0, 0], [-1.75, 1.75], color=KIRMIZI, lw=1, ls="--")
    gi, ki = [(0, 0), (a, b), (b, a)][k]
    A = (-1.6 * np.sin(gi), 1.6 * np.cos(gi)); B = (1.6 * np.sin(ki), -1.6 * np.cos(ki))
    ax.annotate("", xy=(0, 0), xytext=A, arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2, mutation_scale=14))
    ax.annotate("", xy=B, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=2, mutation_scale=14))
    if k > 0:
        ax.plot([0, 1.5 * np.sin(gi)], [0, -1.5 * np.cos(gi)], color=SOLUK, lw=1, ls=":")
    ax.text(-1.25, 0.08, "n₁", ha="left", va="bottom", fontsize=12)
    ax.text(-1.25, -0.1, "n₂", ha="left", va="top", fontsize=12, color=MAVI)
    ax.text(0, -1.95, basliklar[k], ha="center", va="top", fontsize=11)
    ax.set_xlim(-1.35, 1.35); ax.set_ylim(-2.75, 1.8)
fig.subplots_adjust(wspace=0.12)
kaydet(fig, __file__)
