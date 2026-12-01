import sys; sys.path.insert(0, "tools")
from cizim import *

# Yatay boruda akan su: geniş (K) - dar (L) - geniş (M). Dikey açık tüplerdeki su yükseklikleri basıncı gösterir.
# Ölçek: K ve M'de su yüksekliği 0,5 m, L'de 0,1 m (v_K = 2 m/s, v_L = 6 m/s; Bernoulli ile hesaplandı).
fig, ax = sekil(6.4, 3.8); ax.set_aspect("equal"); ax.axis("off")
yc = 0.0                      # boru ekseni
R1, R2 = 0.45, 0.18           # geniş ve dar yarı yükseklik
xs = [0, 2.0, 2.8, 4.2, 5.0, 7.0]
ust = [R1, R1, R2, R2, R1, R1]
alt = [-r for r in ust]
ax.fill_between(xs, alt, ust, color=MAVI_ACIK, lw=0)
ax.plot(xs, ust, color=YAZI, lw=2); ax.plot(xs, alt, color=YAZI, lw=2)
w = 0.24
olcek = 4.0                   # 1 m = 4 birim
tupler = [("K", 1.0, R1, 0.5), ("L", 3.5, R2, 0.1), ("M", 6.0, R1, 0.5)]
for ad, x, r, h in tupler:
    ytop = R1 + 2.6
    ax.add_patch(patches.Rectangle((x - w / 2, r - 0.02), w, h * olcek + 0.02, facecolor=MAVI_ACIK, edgecolor="none"))
    ax.plot([x - w / 2, x - w / 2], [r, ytop], color=YAZI, lw=1.6)
    ax.plot([x + w / 2, x + w / 2], [r, ytop], color=YAZI, lw=1.6)
    ax.plot([x - w / 2, x + w / 2], [r + h * olcek] * 2, color=MAVI, lw=2)
    ax.text(x, ytop + 0.15, ad, ha="center", va="bottom", fontsize=14, fontweight="bold")
# hız okları (uzunluk sürat ile orantılı)
for x, v, r in ((0.35, 2, R1), (3.05, 6, R2), (5.35, 2, R1)):
    L = v * 0.18
    ax.annotate("", xy=(x + L, yc), xytext=(x, yc), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2.2))
ax.text(0.35, -R1 - 0.3, "geniş: yavaş", fontsize=11, va="top", color=KIRMIZI)
ax.text(3.5, -R2 - 0.62, "dar: hızlı", fontsize=11, va="top", ha="center", color=KIRMIZI)
ax.text(6.95, -R1 - 0.3, "geniş: yavaş", fontsize=11, va="top", ha="right", color=KIRMIZI)
# yükseklik farkı
ax.plot([1.0 + w / 2, 3.5 - w / 2], [R1 + 0.5 * olcek] * 2, ls="--", color=SOLUK, lw=1)
ax.annotate("", xy=(2.55, R2 + 0.1 * olcek), xytext=(2.55, R1 + 0.5 * olcek), arrowprops=dict(arrowstyle="<->", color=MAVI, lw=1.3))
ax.text(2.45, 1.6, "basınç\nfarkı", fontsize=10.5, color=MAVI, ha="right", va="center")
ax.text(7.15, 0, "akış", fontsize=11, va="center", color=SOLUK)
ax.set_xlim(-0.2, 7.8); ax.set_ylim(-1.3, 3.6)
kaydet(fig, __file__)
