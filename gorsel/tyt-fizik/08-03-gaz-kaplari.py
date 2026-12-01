import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç tür kap: sabit hacimli kapalı kap, sürtünmesiz pistonlu kap, esnek balon.
rng = np.random.default_rng(3)
fig, ax = sekil(6.4, 3.6)
ax.set_aspect("equal"); ax.axis("off")
def molekul(x0, x1, y0, y1, n):
    ax.plot(rng.uniform(x0, x1, n), rng.uniform(y0, y1, n), "o", color=MAVI, markersize=3.2)
# I: sabit hacimli kap
ax.add_patch(patches.Rectangle((0, 0), 3, 3, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2))
molekul(0.2, 2.8, 0.2, 2.8, 26)
ax.text(1.5, -0.45, "Sabit hacimli kap", ha="center", va="top", fontsize=11)
ax.text(1.5, -1.05, "$P$: $n$, $T$, $V$'ye bağlı", ha="center", va="top", fontsize=11, color=MAVI)
# II: pistonlu kap
x = 4.6
ax.plot([x, x, x + 3, x + 3], [3.6, 0, 0, 3.6], color=YAZI, lw=2)
ax.add_patch(patches.Rectangle((x, 0), 3, 2.2, facecolor=MAVI_ACIK, edgecolor="none"))
ax.add_patch(patches.Rectangle((x + 0.04, 2.2), 2.92, 0.35, facecolor="#8f959e", edgecolor=YAZI, lw=1.2))
molekul(x + 0.2, x + 2.8, 0.2, 2.0, 20)
ax.annotate("", xy=(x + 1.5, 2.6), xytext=(x + 1.5, 3.7), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.8))
ax.text(x + 1.68, 3.1, "$P_0$", color=KIRMIZI, fontsize=13)
ax.text(x + 3.15, 2.38, "piston", va="center", fontsize=10, color=SOLUK)
ax.text(x + 1.5, -0.45, "Pistonlu kap", ha="center", va="top", fontsize=11)
ax.text(x + 1.5, -1.05, r"$P_{gaz} = P_0 + \frac{G}{S}$", ha="center", va="top", fontsize=12, color=MAVI)
# III: esnek balon
cx, cy, r = 11.0, 1.6, 1.3
ax.add_patch(patches.Circle((cx, cy), r, facecolor=MAVI_ACIK, edgecolor=YAZI, lw=2))
ax.plot([cx, cx - 0.1, cx + 0.1, cx], [cy - r, cy - r - 0.12, cy - r - 0.22, cy - r - 0.3], color=SOLUK, lw=1.2)
aci_ = rng.uniform(0, 2 * np.pi, 18); rr = r * 0.8 * np.sqrt(rng.uniform(0, 1, 18))
ax.plot(cx + rr * np.cos(aci_), cy + rr * np.sin(aci_), "o", color=MAVI, markersize=3.2)
for t in np.radians([30, 150, 270, 90, 210, 330]):
    a0 = (cx + (r + 0.75) * np.cos(t), cy + (r + 0.75) * np.sin(t)); a1 = (cx + (r + 0.08) * np.cos(t), cy + (r + 0.08) * np.sin(t))
    if np.degrees(t) == 270: continue
    ax.annotate("", xy=a1, xytext=a0, arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.4))
ax.text(cx + 1.25, cy + 1.35, "$P_0$", color=KIRMIZI, fontsize=13)
ax.text(cx, -0.45, "Esnek balon", ha="center", va="top", fontsize=11)
ax.text(cx, -1.05, "$P_{gaz} = P_0$", ha="center", va="top", fontsize=12, color=MAVI)
ax.set_xlim(-0.3, 13.2); ax.set_ylim(-1.8, 4.0)
kaydet(fig, __file__)
