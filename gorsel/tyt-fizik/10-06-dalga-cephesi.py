import sys; sys.path.insert(0, "tools")
from cizim import *

# Dalga cepheleri: hava (üst) → cam (alt, n = 1,5), gelme açısı 50°. Camda hız ve dalga boyu 2/3'üne iner;
# cephenin önce cama giren ucu yavaşlar, cephe döner ve ışın normale yaklaşır.
fig, ax = sekil(5.6, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.fill_between([-3.2, 3.2], -3, 0, color=MAVI_ACIK)
ax.plot([-3.2, 3.2], [0, 0], color=MAVI, lw=2)
i = np.radians(50); n = 1.5; r = np.arcsin(np.sin(i) / n)
l1 = 0.55; l2 = l1 / n; X = 1.2  # demetin yüzeydeki yarı genişliği
d1 = np.array([np.sin(i), -np.cos(i)]); d2 = np.array([np.sin(r), -np.cos(r)])
def ciz(d, lam, k, ust):
    t = np.array([-d[1], d[0]]); s = np.linspace(-4, 4, 800)
    P = (k * lam) * d + np.outer(s, t)
    y = P[:, 1]; x0 = P[:, 0] - y * d[0] / d[1]  # yüzeye geri izdüşüm
    m = (np.abs(x0) <= X) & ((y >= 0) if ust else (y <= 0)) & (np.abs(P[:, 0]) < 3.1) & (np.abs(y) < 2.7)
    if m.any(): ax.plot(P[m, 0], P[m, 1], color=SARI, lw=2)
for k in range(-6, 8):
    ciz(d1, l1, k, True); ciz(d2, l2, k, False)
ax.annotate("", xy=(0, 0), xytext=-2.9 * d1, arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.6))
ax.annotate("", xy=2.5 * d2, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.6))
ax.plot([0, 0], [-2.7, 2.6], color=SOLUK, lw=1, ls="--")
ax.text(0.08, 2.6, "N", ha="left", va="top", fontsize=11, color=SOLUK)
ax.text(1.0, 1.6, "hava: hızlı,\ncepheler seyrek", ha="left", va="center", fontsize=11)
ax.text(-3.1, -1.9, "cam: yavaş,\ncepheler sık", ha="left", va="center", fontsize=11, color=MAVI)
ax.set_xlim(-3.2, 3.2); ax.set_ylim(-2.8, 2.75)
kaydet(fig, __file__)
