import sys; sys.path.insert(0, "tools")
from cizim import *

# Uçak kanadı kesiti: üstte hava daha hızlı (akım çizgileri sık), basınç düşük; altta yavaş, basınç yüksek.
fig, ax = sekil(6.2, 3.4); ax.set_aspect("equal"); ax.axis("off")
t = np.linspace(0, 1, 300)
c = 4.0; x0 = 1.0
yt = 0.12 * 5 * (0.2969 * np.sqrt(t) - 0.1260 * t - 0.3516 * t**2 + 0.2843 * t**3 - 0.1015 * t**4)
yc = 0.06 * (2 * 0.4 * t - t**2) / 0.16 * (t <= 0.4) + 0.06 * ((1 - 2 * 0.4) + 2 * 0.4 * t - t**2) / 0.36 * (t > 0.4)
xu, yu = x0 + c * t, c * (yc + yt); xl, yl = x0 + c * t, c * (yc - yt)
ax.fill(np.r_[xu, xl[::-1]], np.r_[yu, yl[::-1]], facecolor=SARI_ACIK, edgecolor=SARI, lw=1.8)
# akım çizgileri
X = np.linspace(-0.3, 6.3, 300)
def tumsek(X, a): return a * np.exp(-((X - 2.4) / 1.3) ** 2)
for ofs, a in ((0.75, 0.5), (1.2, 0.35)):
    ax.plot(X, ofs + tumsek(X, a), color=MAVI, lw=1.3)
for ofs, a in ((-0.55, 0.05), (-1.1, 0.03)):
    ax.plot(X, ofs + tumsek(X, a), color=MAVI, lw=1.3)
ax.annotate("", xy=(6.5, 0.75), xytext=(6.2, 0.75), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.3))
ax.annotate("", xy=(6.5, -0.55), xytext=(6.2, -0.55), arrowprops=dict(arrowstyle="-|>", color=MAVI, lw=1.3))
ax.text(-0.3, 2.35, "Üstte hızlı hava → basınç düşük", fontsize=11, color=KIRMIZI)
ax.text(-0.3, -1.65, "Altta yavaş hava → basınç yüksek", fontsize=11, color=YESIL, va="top")
# kaldırma oku
ax.annotate("", xy=(2.6, 2.0), xytext=(2.6, 0.25), arrowprops=dict(arrowstyle="-|>", color=YESIL, lw=3))
ax.text(2.78, 1.72, "kaldırma etkisi", fontsize=11, color=YESIL)
ax.set_xlim(-0.4, 6.7); ax.set_ylim(-2.1, 2.8)
kaydet(fig, __file__)
