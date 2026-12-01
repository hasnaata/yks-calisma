import sys; sys.path.insert(0, "tools")
from cizim import *

# FeS bileşiğinde birleşen Fe ve S kütleleri: mFe/mS = 56/32 = 7/4 (doğru orijinden geçer)
fig, ax = sekil(5.6, 4.0)
x = np.array([0, 7, 14, 21, 28])
ax.plot(x, x * 4 / 7, color=MAVI)
for xi in (7, 14, 21):
    yi = xi * 4 / 7
    ax.plot(xi, yi, "o", color=MAVI, markersize=7, zorder=5)
    ax.plot([xi, xi], [0, yi], ls="--", color=CIZGI, lw=1); ax.plot([0, xi], [yi, yi], ls="--", color=CIZGI, lw=1)
    ax.text(xi - 0.5, yi + 0.7, f"({xi}; {yi:.0f})", ha="right", fontsize=11, color=YAZI)
ax.set_xlim(0, 27); ax.set_ylim(0, 15)
ax.set_xticks([0, 7, 14, 21]); ax.set_yticks([0, 4, 8, 12])
ax.set_xlabel("Demir kütlesi (g)"); ax.set_ylabel("Kükürt kütlesi (g)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.text(17.5, 3.2, "her noktada\n$m_{Fe} : m_S = 7 : 4$", fontsize=12, color=MAVI, ha="left")
kaydet(fig, __file__)
