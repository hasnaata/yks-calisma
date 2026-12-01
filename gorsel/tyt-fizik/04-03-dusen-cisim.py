import sys; sys.path.insert(0, "tools")
from cizim import *

# 2 kg top 20 m'den serbest bırakılıyor (sürtünme yok, g = 10). A: 20 m, B: 15 m, C: yer.
fig, (ax, bx) = plt.subplots(1, 2, figsize=(6.2, 4.0), gridspec_kw={"width_ratios": [1, 2.2]})
ax.axis("off"); ax.set_xlim(-1.2, 3.2); ax.set_ylim(-2.5, 23)
ax.plot([-1, 2], [0, 0], color=SOLUK, lw=1.6)
for x in np.arange(-0.95, 2, 0.3): ax.plot([x, x - 0.2], [0, -0.7], color=CIZGI, lw=1)
ax.plot([0.5, 0.5], [0, 20], ls=":", color=SOLUK, lw=1)
for ad, h, yz in (("A", 20, "A"), ("B", 15, "B (15 m)"), ("C", 0.6, "C")):
    ax.plot(0.5, h, "o", color=MAVI, markersize=12, zorder=5)
    ax.text(0.95, h, yz, va="center", fontsize=12)
ax.annotate("", xy=(-0.5, 20), xytext=(-0.5, 0), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.3))
ax.text(-0.75, 10, "20 m", rotation=90, va="center", ha="center", fontsize=11, color=SOLUK)
ax.text(0.5, -2.3, "yer", ha="center", fontsize=10, color=SOLUK)

ad = ["A", "B", "C"]; ep = [400, 300, 0]; ek = [0, 100, 400]
x = np.arange(3)
bx.bar(x - 0.18, ep, 0.34, color=MAVI, label="$E_p$")
bx.bar(x + 0.18, ek, 0.34, color=YESIL, label="$E_k$")
for i in range(3):
    bx.text(x[i] - 0.18, ep[i] + 10, str(ep[i]), ha="center", fontsize=10, color=MAVI)
    bx.text(x[i] + 0.18, ek[i] + 10, str(ek[i]), ha="center", fontsize=10, color=YESIL)
bx.axhline(400, ls="--", color=SARI, lw=1.4)
bx.text(1.0, 455, "$E_{mek}$ = 400 J (sabit)", ha="center", fontsize=10, color=SARI)
bx.set_xticks(x); bx.set_xticklabels(ad); bx.set_ylim(0, 490); bx.set_xlim(-0.6, 2.6)
bx.set_ylabel("Enerji (J)")
for s in ("top", "right"): bx.spines[s].set_visible(False)
bx.legend(loc="center", frameon=False, fontsize=11, bbox_to_anchor=(0.72, 0.55))
fig.tight_layout()
kaydet(fig, __file__)
