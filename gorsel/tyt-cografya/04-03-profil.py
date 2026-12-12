import sys; sys.path.insert(0, "tools")
from cizim import *

# İzohips haritasından A–B profili. Eşyükselti aralığı 100 m.
f = lambda x, y: 430 * np.exp(-((x - 3.2) ** 2 / 3 + (y - 2) ** 2 / 1.1)) + 320 * np.exp(-((x - 7.4) ** 2 / 1.6 + (y - 2) ** 2 / 0.9)) + 40
x, y = np.meshgrid(np.linspace(0, 10, 400), np.linspace(0, 4, 160))
fig, (ust, alt) = plt.subplots(2, 1, figsize=(6.2, 5.4), gridspec_kw=dict(height_ratios=[1, 1.05], hspace=0.08), sharex=True)
ust.set_aspect("equal"); ust.axis("off")
cs = ust.contour(x, y, f(x, y), levels=[100, 200, 300, 400], colors=SARI, linewidths=1.3)
def brentq(g, a, b):
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if g(a) * g(m) > 0 else (a, m)
    return (a + b) / 2
yer_ = []
for s_ in (100, 200, 300, 400):
    yer_.append((3.2, brentq(lambda t: f(3.2, t) - s_, 2, 4)))
for s_ in (100, 200, 300):
    yer_.append((7.4, brentq(lambda t: f(7.4, t) - s_, 2, 4)))
ust.clabel(cs, fmt="%d", fontsize=10, manual=yer_, inline_spacing=2)
ust.plot([0.4, 9.6], [2, 2], color=KIRMIZI, lw=1.6)
for xx, ad in ((0.4, "A"), (9.6, "B")):
    ust.plot(xx, 2, "o", color=KIRMIZI, markersize=6); ust.text(xx, 2.2, ad, ha="center", va="bottom", fontsize=13, weight="bold", color=KIRMIZI)
ust.set_ylim(0, 4)
# profil
xs = np.linspace(0.4, 9.6, 600); zs = f(xs, 2)
alt.plot(xs, zs, color=YESIL, lw=2.4)
alt.fill_between(xs, 0, zs, color=YESIL_ACIK)
for s in (100, 200, 300, 400):
    kes = np.where(np.diff(np.sign(zs - s)))[0]
    for k in kes:
        xk = xs[k]
        alt.plot([xk, xk], [s, 560], color=SOLUK, lw=0.8, ls=(0, (3, 2)))
        alt.plot(xk, s, "o", color=YAZI, markersize=4)
alt.set_ylim(0, 560); alt.set_yticks([0, 100, 200, 300, 400, 500]); alt.set_ylabel("Yükselti (m)", fontsize=11)
alt.grid(axis="y", color=CIZGI, lw=0.6); alt.set_axisbelow(True)
alt.set_xticks([0.4, 9.6]); alt.set_xticklabels(["A", "B"], fontsize=13, color=KIRMIZI, weight="bold")
for s_ in ("top", "right"): alt.spines[s_].set_visible(False)
alt.set_xlim(0, 10)
print(zs.max(), f(7.4, 2), zs[0], zs[-1])
kaydet(fig, __file__)
