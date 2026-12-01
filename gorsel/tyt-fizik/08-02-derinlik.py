import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda 1 m derin su dolu tank; K, L, M noktaları 0,2 m, 0,5 m, 0,8 m derinlikte (ölçekli).
# Sağda P-h grafiği: P = h·d·g, d = 1000 kg/m³, g = 10 m/s².
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.4), gridspec_kw={"width_ratios": [1.2, 1.1], "wspace": 0.45})
a1.set_aspect("equal"); a1.axis("off")
W, H, T = 1.6, 1.0, 1.15
a1.add_patch(patches.Rectangle((0, 0), W, H, facecolor=MAVI_ACIK, edgecolor="none"))
a1.plot([0, 0, W, W], [T, 0, 0, T], color=YAZI, lw=2.2)
a1.plot([0, W], [H, H], color=MAVI, lw=1.6)
noktalar = (("K", 0.35, 0.2), ("L", 0.85, 0.5), ("M", 1.35, 0.8))
for ad, x, h in noktalar:
    y = H - h
    a1.annotate("", xy=(x, y), xytext=(x, H), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.1, shrinkA=0, shrinkB=3))
    a1.plot(x, y, "o", color=KIRMIZI, markersize=7, zorder=5)
    a1.text(x + 0.07, y, ad, color=KIRMIZI, fontsize=13, va="center", fontweight="bold")
    a1.text(x - 0.07, H - h / 2, str(h).replace(".", ","), ha="right", va="center", fontsize=10.5, color=SOLUK)
a1.text(W / 2, -0.12, "su (d = 1000 kg/m³)", ha="center", va="top", fontsize=11)
a1.text(-0.05, H, "yüzey", ha="right", va="center", fontsize=10.5, color=MAVI)
a1.set_xlim(-0.35, W + 0.05); a1.set_ylim(-0.3, T + 0.05)

hs = np.array([0, 1.0]); a2.plot(hs, 10000 * hs, color=MAVI)
for ad, x, h in noktalar:
    p = 10000 * h
    a2.plot([h, h], [0, p], ls=":", color=SOLUK, lw=1); a2.plot([0, h], [p, p], ls=":", color=SOLUK, lw=1)
    a2.plot(h, p, "o", color=KIRMIZI, markersize=7, zorder=5)
    a2.text(h - 0.04, p + 300, ad, color=KIRMIZI, fontsize=12, fontweight="bold", ha="right")
a2.set_xlim(0, 1.05); a2.set_ylim(0, 10500)
a2.set_xticks([0, 0.2, 0.5, 0.8, 1.0]); a2.set_xticklabels(["0", "0,2", "0,5", "0,8", "1"])
a2.set_yticks([2000, 5000, 8000]); a2.set_yticklabels(["2000", "5000", "8000"])
for s in ("top", "right"): a2.spines[s].set_visible(False)
a2.set_xlabel("Derinlik h (m)"); a2.set_ylabel("Basınç P (Pa)")
kaydet(fig, __file__)
