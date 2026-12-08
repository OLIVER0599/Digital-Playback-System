"""As-built schematic of the whole chain (what is on my breadboards).
Solid = counted/verified on the real build. Dashed orange = as designed, not traced or value not recorded.
Run:  python3 as_built.py   (writes ../as_built_schematic.png)"""
import os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch

K = "#1a1a1a"; ORG = "#c25e00"; RED = "#b00020"; BLU = "#0b5fa5"
fig, ax = plt.subplots(figsize=(20, 21.5)); ax.set_xlim(0, 24); ax.set_ylim(0.4, 26.0); ax.axis("off")

def ln(pts, c=K, ls="-", lw=2.2):
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c, ls=ls, lw=lw, solid_capstyle="round")
def dot(x, y, c=K): ax.plot(x, y, "o", color=c, ms=6)
def txt(x, y, s, **k):
    k.setdefault("fontsize", 11); k.setdefault("color", K); ax.text(x, y, s, **k)
def zig_h(x0, x1, y, lab, c=K, ls="-", above=True):
    n = 6; step = (x1 - x0 - 0.5) / n; pts = [(x0, y), (x0 + 0.25, y)]
    for i in range(n): pts.append((x0 + 0.25 + step * (i + 0.5), y + (0.16 if i % 2 == 0 else -0.16)))
    pts += [(x1 - 0.25, y), (x1, y)]; ln(pts, c, ls)
    txt((x0 + x1) / 2, y + (0.3 if above else -0.3), lab, ha="center", va="bottom" if above else "top", color=c, fontsize=10.5)
def zig_v(x, y0, y1, lab, c=K, ls="-", side="r"):
    n = 6; y0, y1 = max(y0, y1), min(y0, y1); step = (y0 - y1 - 0.5) / n
    pts = [(x, y0), (x, y0 - 0.25)]
    for i in range(n): pts.append((x + (0.16 if i % 2 == 0 else -0.16), y0 - 0.25 - step * (i + 0.5)))
    pts += [(x, y1 + 0.25), (x, y1)]; ln(pts, c, ls)
    txt(x + (0.28 if side == "r" else -0.28), (y0 + y1) / 2, lab, ha="left" if side == "r" else "right", va="center", color=c, fontsize=10.5)
def cap_h(x, y, lab, gap=0.22, above=True):
    ln([(x - 0.9, y), (x - gap / 2, y)]); ln([(x + gap / 2, y), (x + 0.9, y)])
    ln([(x - gap / 2, y - 0.4), (x - gap / 2, y + 0.4)], lw=3); ln([(x + gap / 2, y - 0.4), (x + gap / 2, y + 0.4)], lw=3)
    txt(x, y + (0.5 if above else -0.5), lab, ha="center", va="bottom" if above else "top", fontsize=10.5)
def cap_v(x, y, lab, gap=0.22, side="r"):
    ln([(x, y + 0.9), (x, y + gap / 2)]); ln([(x, y - gap / 2), (x, y - 0.9)])
    ln([(x - 0.4, y + gap / 2), (x + 0.4, y + gap / 2)], lw=3); ln([(x - 0.4, y - gap / 2), (x + 0.4, y - gap / 2)], lw=3)
    txt(x + (0.55 if side == "r" else -0.55), y, lab, va="center", ha="left" if side == "r" else "right", fontsize=10.5)
def gnd(x, y):
    ln([(x, y), (x, y - 0.2)]);
    for i, w in enumerate((0.45, 0.3, 0.15)): ln([(x - w, y - 0.2 - 0.14 * i), (x + w, y - 0.2 - 0.14 * i)], lw=2)
def opamp(x, y, w=2.4, h=2.4, c=K, ls="-", name="741"):
    ax.add_patch(Polygon([(x, y + h / 2), (x, y - h / 2), (x + w, y)], closed=True, fc="#f4f1e6", ec=c, ls=ls, lw=2.2))
    txt(x + 0.75, y, name, fontsize=12, weight="bold", va="center")
    txt(x + 0.12, y + h / 4, "-", fontsize=15, va="center"); txt(x + 0.12, y - h / 4, "+", fontsize=13, va="center")
    ln([(x + w * 0.5, y + h * 0.25), (x + w * 0.5, y + h / 2 + 0.5)], RED); txt(x + w * 0.5, y + h / 2 + 0.55, "+9 V (pin 7)", color=RED, ha="center", fontsize=9.5)
    ln([(x + w * 0.5, y - h * 0.25), (x + w * 0.5, y - h / 2 - 0.5)], BLU); txt(x + w * 0.5, y - h / 2 - 0.65, "-9 V (pin 4)", color=BLU, ha="center", va="top", fontsize=9.5)
    return (x, y + h / 4), (x, y - h / 4), (x + w, y)   # inv, noninv, out

# ============================================================ panel A: Uno + ladder + DAC amp
txt(0.2, 25.6, "As-built schematic: Arduino Uno, R-2R DAC, low-pass filter, volume stage, headphone jack", fontsize=17, weight="bold")
txt(0.2, 25.1, "Solid = counted or verified on the real build.  Dashed orange = as designed, not traced or value not recorded.", fontsize=11.5, color="#444")
txt(0.2, 24.7, "All grounds are one common ground (battery junction, Uno GND, scope clips).  Every 741: pin 7 = +9 V, pin 4 = -9 V.", fontsize=11.5, color="#444")
txt(0.2, 24.0, "A.  DAC: 8-bit R-2R ladder (R = 10 kΩ, 2R = 20 kΩ) and 741 summing stage", fontsize=13.5, weight="bold", color=BLU)
RAIL = 22.4; nx = [3.4 + 1.5 * i for i in range(8)]
# terminator 2R to ground, at the LSB node
ln([(2.4, RAIL), (nx[0], RAIL)]); ln([(2.4, RAIL), (2.4, RAIL - 0.5)]); zig_v(2.4, RAIL - 0.5, RAIL - 1.9, "20 kΩ", side="l"); ln([(2.4, RAIL - 1.9), (2.4, RAIL - 2.3)]); gnd(2.4, RAIL - 2.3)
for i in range(7): zig_h(nx[i], nx[i + 1], RAIL, "10 kΩ" if i == 0 else "")
for i, x in enumerate(nx):
    dot(x, RAIL)
    ln([(x, RAIL), (x, RAIL - 0.5)]); zig_v(x, RAIL - 0.5, RAIL - 1.9, "20 kΩ" if i in (0, 7) else "", side="r")
    ln([(x, RAIL - 1.9), (x, 19.85)])
    txt(x + 0.12, RAIL - 2.3, f"D{i}" + (" (LSB)" if i == 0 else " (MSB)" if i == 7 else ""), fontsize=10, va="center", weight="bold")
ax.add_patch(FancyBboxPatch((3.0, 18.9), 11.2, 0.95, boxstyle="round,pad=0.05", fc="#dbe9ff", ec=K, lw=2))
txt(8.6, 19.38, "Arduino Uno: Timer1 interrupt at 8 kHz writes one byte to PORTD (pins D0 to D7)", ha="center", va="center", fontsize=11, weight="bold")
ln([(nx[7], RAIL), (nx[7] + 0.0, RAIL)]); zig_h(nx[7], nx[7] + 2.4, RAIL, "20 kΩ")
OX, OY = 17.0, RAIL - 0.6
inv, noninv, out = opamp(OX, OY)
ln([(nx[7] + 2.4, RAIL), (OX, RAIL)]); dot(nx[7] + 2.7, RAIL)
FB = OY + 1.2 + 1.7
ln([(nx[7] + 2.7, RAIL), (nx[7] + 2.7, FB), (OX + 0.8, FB)], c=ORG, ls="--")
zig_h(OX + 0.8, OX + 2.3, FB, "R2: value not recorded", c=ORG, ls="--")
ln([(OX + 2.3, FB), (OX + 2.9, FB), (OX + 2.9, out[1])], c=ORG, ls="--")
ln([out, (OX + 5.0, out[1])]); dot(OX + 2.9, out[1]); txt(OX + 5.1, out[1], "vDAC", fontsize=12.5, weight="bold", va="center")
ln([noninv, (OX - 1.1, noninv[1]), (OX - 1.1, noninv[1] - 0.3)], c=ORG, ls="--")
zig_v(OX - 1.1, noninv[1] - 0.3, noninv[1] - 1.6, "", c=ORG, ls="--")
txt(OX - 1.1, noninv[1] - 1.8, "10 kΩ offset trimpot\n(ends not traced)", c=ORG, ha="center", va="top", fontsize=10) if False else txt(OX - 1.1, noninv[1] - 1.8, "10 kΩ offset trimpot\n(wiper to + input,\nends not traced)", color=ORG, ha="center", va="top", fontsize=10)

# ============================================================ panel B: low-pass filter
BT = 18.0; BY = BT - 5.4
txt(0.2, BT, "B.  Low-pass filter: unity-gain Sallen-Key, f0 ≈ 3.25 kHz, Q ≈ 0.74", fontsize=13.5, weight="bold", color=BLU)
txt(0.4, BY, "vDAC", fontsize=12.5, weight="bold", va="center"); ln([(1.3, BY), (1.6, BY)])
zig_h(1.6, 3.8, BY, "R1  330 Ω"); ln([(3.8, BY), (4.8, BY)]); dot(4.5, BY); txt(4.5, BY - 0.3, "A", ha="center", va="top", fontsize=11)
zig_h(4.8, 7.0, BY, "R2  330 Ω"); ln([(7.0, BY), (8.5, BY)]); dot(7.7, BY); txt(7.5, BY + 0.12, "B", ha="right", va="bottom", fontsize=11)
bi, bn, bo = opamp(8.5, BY + 0.6)
txt(8.4, BY - 0.35, "pin 3", fontsize=9, ha="right", va="top", color="#444"); txt(7.9, bi[1] + 0.1, "pin 2", fontsize=9, ha="right", va="bottom", color="#444")
ln([(7.7, BY), (7.7, BY - 0.7)]); cap_v(7.7, BY - 1.6, "C2  100 nF (104)", side="l"); ln([(7.7, BY - 2.5), (7.7, BY - 2.8)]); gnd(7.7, BY - 2.8)
FBb = BY + 0.6 + 1.2 + 1.3
ln([bi, (8.0, bi[1]), (8.0, FBb), (11.9, FBb), (11.9, bo[1])]); dot(11.9, bo[1])
txt(10.0, FBb + 0.12, "pin 2 wired straight to pin 6 (unity gain)", ha="center", fontsize=9.5, va="bottom", color="#444")
C1y = FBb + 1.0
ln([(4.5, BY), (4.5, C1y), (6.6, C1y)]); cap_h(7.5, C1y, "C1  220 nF (224)", above=True); ln([(8.4, C1y), (12.6, C1y), (12.6, bo[1])]); dot(12.6, bo[1])
ln([bo, (14.4, bo[1])]); txt(14.5, bo[1], "vLPF", fontsize=12.5, weight="bold", va="center")

# ============================================================ panel C: volume stage + jack
CT = 8.4; CY = CT - 4.6
txt(0.2, CT, "C.  Volume stage (inverting amplifier, pot as feedback) and headphone jack", fontsize=13.5, weight="bold", color=BLU)
txt(0.4, CY, "vLPF", fontsize=12.5, weight="bold", va="center"); ln([(1.3, CY), (1.6, CY)])
cap_h(2.3, CY, "C  220 nF", above=True); ln([(3.2, CY), (3.6, CY)])
zig_h(3.6, 5.6, CY, "R1  10 kΩ"); ln([(5.6, CY), (7.2, CY)]); dot(6.6, CY)
ci, cn, co = opamp(7.2, CY - 0.6)
txt(6.85, CY + 0.12, "pin 2", fontsize=9, ha="left", va="bottom", color="#444"); txt(7.1, cn[1] - 0.25, "pin 3", fontsize=9, ha="right", va="top", color="#444")
ln([cn, (6.6, cn[1]), (6.6, cn[1] - 0.4)]); gnd(6.6, cn[1] - 0.4)
potY = CY + 3.0
ln([(6.6, CY), (6.6, potY), (7.4, potY)]); zig_h(7.4, 9.6, potY, "B10K pot (linear): feedback resistor")
ln([(9.6, potY), (10.6, potY), (10.6, co[1])]); dot(10.6, co[1])
ln([(8.5, potY - 0.75), (8.5, potY - 0.2)]); ax.annotate("", xy=(8.5, potY - 0.15), xytext=(8.5, potY - 0.6), arrowprops=dict(arrowstyle="-|>", color=K, lw=2))
ln([(8.5, potY - 0.75), (10.2, potY - 0.75), (10.2, potY)]); dot(10.2, potY)
txt(10.9, potY - 0.95, "wiper tied to the output end", fontsize=9.5, va="top", color="#444")
ln([co, (11.4, co[1])]); zig_h(11.4, 13.4, co[1], "330 Ω"); ln([(13.4, co[1]), (14.6, co[1])]); dot(14.6, co[1])
txt(10.0, co[1] - 0.25, "pin 6", fontsize=9, va="top", color="#444")
t2, t5, t3 = CY - 0.1, CY - 0.95, CY - 1.8
ax.add_patch(FancyBboxPatch((17.0, CY - 2.5), 5.2, 3.2, boxstyle="round,pad=0.05", fc="#ece6f7", ec=K, lw=2))
txt(19.6, CY + 0.35, "3.5 mm stereo jack (Jaycar PS0133)", ha="center", fontsize=11, weight="bold")
ln([(14.6, co[1]), (14.6, t2), (17.0, t2)]); ln([(14.6, co[1]), (14.6, t5), (17.0, t5)])
txt(17.2, t2 - 0.05, "tab 2: tip = LEFT", va="center", fontsize=10.5, color=BLU); txt(17.2, t5 - 0.05, "tab 5: ring = RIGHT", va="center", fontsize=10.5, color="#b06000")
ln([(17.0, t3), (16.4, t3)]); gnd(16.4, t3); txt(17.2, t3 - 0.05, "tab 3: sleeve = GND", va="center", fontsize=10.5)
txt(19.6, CY - 2.95, "tabs 1 and 4 (switch contacts) left empty", ha="center", fontsize=9.5, color="#555")
txt(14.8, co[1] - 0.45, "tabs 2 + 5\njoined", fontsize=9.5, ha="left", va="top", color="#444")

fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "as_built_schematic.png"), dpi=100, bbox_inches="tight", facecolor="white")
print("ok")
