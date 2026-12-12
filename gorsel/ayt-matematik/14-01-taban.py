import sys; sys.path.insert(0, "tools")
from cizim import *

# Sol: log_2, log_3, log_9; y = 1 doğrusu her eğriyi x = taban noktasında keser. Sağ: log_(1/2), log_(1/3), log_(1/9).
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.5, 3.8))
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
xs = np.linspace(0.02, 10.2, 500)
renkler = [MAVI, YESIL, SARI]
for ax in (a1, a2):
    eksenler(ax, x=(-0.8, 10.8), y=(-3.4, 3.6))
    ax.set_xticks([1, 2, 3, 9]); ax.set_xticklabels(["1", "2", "3", "9"]); ax.set_yticks([-3, -2, -1, 1, 2, 3]); ax.set_yticklabels([])
for t, r in zip([2, 3, 9], renkler):
    a1.plot(xs, np.log(xs) / np.log(t), color=r)
    a2.plot(xs, -np.log(xs) / np.log(t), color=r)
a1.axhline(1, color=KIRMIZI, ls="--", lw=1.2); a1.text(-0.7, 1.15, "1", fontsize=11, color=KIRMIZI)
for t, r in zip([2, 3, 9], renkler): nokta(a1, t, 1, renk=r)
a1.text(10.2, 3.3, "log₂x", color=MAVI, fontsize=11, ha="right", bbox=kutu)
a1.text(10.6, 2.15, "log₃x", color=YESIL, fontsize=11, ha="right", va="bottom", bbox=kutu)
a1.text(10.6, 0.25, "log₉x", color=SARI, fontsize=11, ha="right", bbox=kutu)
a2.text(10.4, -3.1, "log₁/₂x", color=MAVI, fontsize=11, ha="right", va="top", bbox=kutu)
a2.text(10.6, -2.25, "log₁/₃x", color=YESIL, fontsize=11, ha="right", va="top", bbox=kutu)
a2.text(10.6, -0.25, "log₁/₉x", color=SARI, fontsize=11, ha="right", va="top", bbox=kutu)
a2.set_xticks([1]); a2.set_xticklabels([""]); a2.text(1.15, 0.3, "1", fontsize=11, color=SOLUK)
a1.set_title("a > 1", fontsize=12, color=YAZI); a2.set_title("0 < a < 1", fontsize=12, color=YAZI)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
