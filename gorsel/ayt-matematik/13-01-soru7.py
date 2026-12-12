import sys; sys.path.insert(0, "tools")
from cizim import *

# y = a^x (a = 3), y = b^x (b = 1,5), y = c^x (c = 0,5)
fig, ax = sekil(5.2, 3.8)
eksenler(ax, x=(-3.0, 3.0), y=(-0.5, 5.5), izgara=False)
for t, ad, renk in ((3.0, "y = aˣ", MAVI), (1.5, "y = bˣ", YESIL), (0.5, "y = cˣ", KIRMIZI)):
    xs = np.linspace(-2.9, 2.9, 400); ys = t ** xs; m = ys <= 5.2
    ax.plot(xs[m], ys[m], color=renk)
    xe = xs[m][-1] if t > 1 else xs[m][0]
    if t == 3.0: ax.text(1.65, 5.0, ad, color=renk, fontsize=12, ha="left")
    elif t == 1.5: ax.text(2.95, 3.0, ad, color=renk, fontsize=12, ha="left")
    else: ax.text(-1.6, 2.2, ad, color=renk, fontsize=12, ha="right")
nokta(ax, 0, 1, renk=YAZI)
ax.set_xticks([]); ax.set_yticks([])
kaydet(fig, __file__)
