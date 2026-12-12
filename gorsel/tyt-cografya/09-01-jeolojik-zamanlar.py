import sys; sys.path.insert(0, "tools")
from cizim import *

# Jeolojik zamanlar, ölçekli zaman şeridi (milyon yıl önce). Üst şerit: Dünya'nın bütün tarihi (4.600 milyon yıl).
# Alt şerit: son 541 milyon yılın büyütülmüşü. Sınırlar: 541, 252, 66 milyon yıl önce.
zaman = [(4600, 541, "Prekambriyen", "#d9dde6"), (541, 252, "Paleozoyik\n(I. zaman)", MAVI_ACIK),
         (252, 66, "Mesozoyik\n(II. zaman)", YESIL_ACIK), (66, 0, "Senozoyik\n(III. zaman)", SARI_ACIK)]
kenar = {"Prekambriyen": SOLUK, "Paleozoyik\n(I. zaman)": MAVI, "Mesozoyik\n(II. zaman)": YESIL, "Senozoyik\n(III. zaman)": SARI}
fig, ax = sekil(6.4, 3.3)
ax.axis("off")
# üst şerit: 4600 -> 0 eşlenir 0 -> 10
u = lambda t: 10 * (4600 - t) / 4600
for a, b, ad, renk in zaman:
    ax.add_patch(patches.Rectangle((u(a), 3), u(b) - u(a), 1, facecolor=renk, edgecolor=kenar[ad], lw=1.2))
ax.text(u(4600) + 4.4, 3.5, "Prekambriyen (İlkel zaman)", ha="center", va="center", fontsize=12)
ax.text(0, 4.25, "4.600", fontsize=11, ha="left", color=SOLUK)
ax.text(10, 4.25, "Bugün", fontsize=11, ha="right", color=SOLUK)
ax.text(5, 4.85, "Dünya'nın bütün tarihi (milyon yıl önce)", fontsize=12, ha="center", color=YAZI)
# büyütme çizgileri
ax.plot([u(541), 0], [3, 1.6], color=SOLUK, lw=0.9, ls=(0, (3, 2)))
ax.plot([10, 10], [3, 1.6], color=SOLUK, lw=0.9, ls=(0, (3, 2)))
# alt şerit: 541 -> 0 eşlenir 0 -> 10
a_ = lambda t: 10 * (541 - t) / 541
for a, b, ad, renk in zaman[1:]:
    ax.add_patch(patches.Rectangle((a_(a), 0), a_(b) - a_(a), 1.6, facecolor=renk, edgecolor=kenar[ad], lw=1.2))
    if b > 0: ax.text((a_(a) + a_(b)) / 2, 0.8, ad, ha="center", va="center", fontsize=11, color=kenar[ad])
    else: ax.text(9.9, 2.05, ad.replace("\n", " "), ha="right", va="center", fontsize=11, color=kenar[ad])
for t in (541, 252, 66):
    ax.text(a_(t), -0.2, f"{t}", ha="center", va="top", fontsize=11, color=SOLUK)
ax.text(10, -0.2, "0", ha="center", va="top", fontsize=11, color=SOLUK)
ax.text(5, -0.95, "Son 541 milyon yıl (büyütülmüş)", ha="center", va="top", fontsize=12, color=YAZI)
ax.set_xlim(-0.3, 10.3); ax.set_ylim(-1.6, 5.2)
kaydet(fig, __file__)
