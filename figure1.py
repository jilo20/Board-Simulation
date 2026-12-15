"""Figure 1, Conceptual framework of TIMBLE, sized for short bond paper (8.5 x 11 in)."""
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle

W, H = 6.5, 9.0  # inches: fits inside 1-1.5 in margins on short bond paper
FONT = "Times New Roman"
FS = 10.5

fig = plt.figure(figsize=(W, H), dpi=300)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(H, 0)  # y grows downward
ax.axis("off")

BOX = dict(facecolor="#efefef", edgecolor="#333333", linewidth=0.9)
ARROW = dict(color="#222222", lw=1.0)


def box(x, y, w, h, title, body="", fs=FS):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.06", **BOX))
    lines = body.split("\n") if body else []
    step = fs * 1.28 / 72
    top = y + h / 2 - step * len(lines) / 2
    ax.text(x + w / 2, top, title, ha="center", va="center", fontsize=fs + 0.5,
            family=FONT, weight="bold")
    for i, line in enumerate(lines):
        ax.text(x + w / 2, top + step * (i + 1), line, ha="center", va="center",
                fontsize=fs, family=FONT)
    return (x, y, w, h)


def frame(x, y, w, h, label, dashed=False, right=False):
    ax.add_patch(Rectangle((x, y), w, h, fill=False, edgecolor="#555555", linewidth=1.0,
                           linestyle=(0, (4, 3)) if dashed else "-"))
    ax.text(x + w - 0.08 if right else x + 0.08, y + 0.08, label, ha="right" if right else "left", va="top", fontsize=FS + 0.5,
            family=FONT, weight="bold")


def arrow(points, label=None, label_at=None):
    xs, ys = zip(*points)
    if len(points) > 2:
        ax.plot(xs[:-1], ys[:-1], **ARROW)
    ax.annotate("", xy=points[-1], xytext=points[-2],
                arrowprops=dict(arrowstyle="-|>,head_width=0.22,head_length=0.45",
                                shrinkA=0, shrinkB=0, **ARROW))
    if label:
        lx, ly = label_at
        ax.text(lx, ly, label, ha="center", va="center", fontsize=FS - 1, family=FONT,
                style="italic", bbox=dict(facecolor="white", edgecolor="none", pad=1))


# ---------------- INPUT ----------------
frame(0.05, 0.05, 6.4, 2.25, "INPUT")
bw, bh, gap = 2.0, 0.86, 0.12
x0 = (W - 3 * bw - 2 * gap) / 2
box(x0, 0.38, bw, bh, "Enrollment history", "registrar class rosters")
box(x0 + bw + gap, 0.38, bw, bh, "Curricula", "subjects and prerequisites\n(prospectus)")
box(x0 + 2 * (bw + gap), 0.38, bw, bh, "Faculty and rooms", "maximum loads, seniority,\nroom types")
x1 = (W - 2 * 3.06 - gap) / 2
box(x1, 1.34, 3.06, bh, "Preferences", "Must / Can / Cannot Teach,\npreferred and unavailable times,\npreferred and not-allowed rooms")
box(x1 + 3.06 + gap, 1.34, 3.06, bh, "Term configuration", "curricula offered, failing rates,\ntimeslot and teaching-day rules")

arrow([(W / 2, 2.30), (W / 2, 2.52)])

# ---------------- PROCESS ----------------
frame(0.05, 2.52, 6.4, 4.3, "PROCESS")
pw, ph = 1.9, 0.86
pg = (6.2 - 3 * pw) / 2
px = [0.15 + i * (pw + pg) for i in range(3)]
py = 2.88
box(px[0], py, pw, ph, "Forecast", "demand per subject\n→ sections\n→ course offerings")
box(px[1], py, pw, ph, "Snapshot", "one frozen copy\nof every input")
box(px[2], py, pw, ph, "Domains", "permission and score\nmatrices (0 to 1)")
arrow([(px[0] + pw, py + ph / 2), (px[1], py + ph / 2)])
arrow([(px[1] + pw, py + ph / 2), (px[2], py + ph / 2)])

# Hybrid solve frame
hy, hh = 4.02, 1.38
frame(0.15, hy, 6.2, hh, "Hybrid solve within one time limit T", dashed=True, right=True)
hw, hgap = 1.34, 0.21
hx = [0.27 + i * (hw + hgap) for i in range(4)]
hby, hbh = hy + 0.36, 0.9
box(hx[0], hby, hw, hbh, "CP-SAT", "first half (T/2)\nall classes, H1–H5,\nmaximize score", fs=FS - 0.5)
box(hx[1], hby, hw, hbh, "RL agent", "5 sweeps", fs=FS - 0.5)
box(hx[2], hby, hw, hbh, "CP-SAT", "second half (T/2)\nstarts from the\nRL timetable", fs=FS - 0.5)
box(hx[3], hby, hw, hbh, "RL agent", "polish", fs=FS - 0.5)
for i in range(3):
    arrow([(hx[i] + hw, hby + hbh / 2), (hx[i + 1], hby + hbh / 2)])

# Domains -> first CP-SAT (elbow routed through the gap above the hybrid frame)
mid = (py + ph + hy) / 2
arrow([(px[2] + pw / 2, py + ph), (px[2] + pw / 2, mid), (hx[0] + hw / 2, mid), (hx[0] + hw / 2, hby)])

# Rule checker diamond
cx, cy, dw, dh = W / 2, 6.1, 1.8, 0.98
ax.add_patch(Polygon([(cx, cy - dh / 2), (cx + dw / 2, cy), (cx, cy + dh / 2), (cx - dw / 2, cy)],
                     closed=True, **BOX))
ax.text(cx, cy, "Independent\nrule checker", ha="center", va="center", fontsize=FS - 0.5,
        family=FONT, weight="bold", linespacing=1.2)
# last RL agent -> checker
arrow([(hx[3] + hw / 2, hby + hbh), (hx[3] + hw / 2, hy + hh + 0.12), (cx, hy + hh + 0.12), (cx, cy - dh / 2)])

# Infeasible branch from first CP-SAT
ew, eh = 1.6, 0.74
box(0.22, cy - eh / 2, ew, eh, "Conflict report", "hard constraints\nthat cannot all hold", fs=FS - 0.5)
arrow([(hx[0] + hw / 2, hby + hbh), (hx[0] + hw / 2, cy - eh / 2)], "infeasible", (hx[0] + hw / 2 + 0.42, hy + hh + 0.13))

# Rule broken branch
box(W - 0.22 - ew, cy - eh / 2, ew, eh, "Run error", "timetable not saved", fs=FS - 0.5)
arrow([(cx + dw / 2, cy), (W - 0.22 - ew, cy)], "rule broken", ((cx + dw / 2 + W - 0.22 - ew) / 2, cy - 0.17))

# pass -> output
arrow([(cx, cy + dh / 2), (cx, 7.0)], "valid", (cx + 0.3, 6.78))

# ---------------- OUTPUT ----------------
frame(0.05, 7.0, 6.4, 1.95, "OUTPUT")
ow, oh, og = 2.0, 1.42, 0.12
ox = (W - 3 * ow - 2 * og) / 2
oy = 7.38
box(ox, oy, ow, oh, "Timetable", "a timeslot, room\nand faculty member\nfor every section")
box(ox + ow + og, oy, ow, oh, "Department sheets", "subject offering,\nfaculty load and\nroom assignments\n(screen and Excel)")
box(ox + 2 * (ow + og), oy, ow, oh, "Results and logs", "category scores,\nprogress, comparison\nwith CP-SAT alone")

out = sys.argv[1] if len(sys.argv) > 1 else "figure1.png"
fig.savefig(out, dpi=300)
print(out)
