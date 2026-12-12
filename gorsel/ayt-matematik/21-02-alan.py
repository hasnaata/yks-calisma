import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda: y = 2x altında [0, 3], üçgen, alan 9. Sağda: y = x² altında [0, 2], alan 8/3.
fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.4))
ax = axs[0]
eksenler(ax, x=(0, 3.8), y=(0, 7.2))
ax.set_xticks([1, 2, 3]); ax.set_xticklabels(["1", "2", "3"])
ax.set_yticks([2, 4, 6]); ax.set_yticklabels(["2", "4", "6"])
ax.fill_between([0, 3], [0, 6], color=MAVI_ACIK)
ax.plot([0, 3.4], [0, 6.8], color=MAVI)
ax.plot([3, 3], [0, 6], color=MAVI, lw=1.4)
ax.text(1.95, 1.3, "9", fontsize=16, color=MAVI, ha="center")
ax.text(0.25, 5.4, "y = 2x", fontsize=12, color=MAVI)
ax.set_title("Üçgen: 3 · 6 ÷ 2 = 9", fontsize=12)
ax = axs[1]
eksenler(ax, x=(0, 2.5), y=(0, 4.8))
ax.set_xticks([1, 2]); ax.set_xticklabels(["1", "2"])
ax.set_yticks([1, 2, 3, 4]); ax.set_yticklabels(["1", "2", "3", "4"])
t = np.linspace(0, 2, 200)
ax.fill_between(t, t * t, color=YESIL_ACIK)
t2 = np.linspace(0, 2.15, 200)
ax.plot(t2, t2 * t2, color=YESIL)
ax.plot([2, 2], [0, 4], color=YESIL, lw=1.4)
ax.text(1.55, 0.7, "8/3", fontsize=16, color=YESIL, ha="center")
ax.text(0.2, 3.4, "y = x²", fontsize=12, color=YESIL)
ax.set_title("Eğri altı: 8/3", fontsize=12)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
