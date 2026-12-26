import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch, Circle
import os
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "png")
os.makedirs(OUT, exist_ok=True)

CL, CW = 301.6, 228.6
def case(ax, title):
    ax.add_patch(FancyBboxPatch((0, 0), CL, CW, boxstyle="round,pad=0,rounding_size=16", fc="#f2f2f2", ec="black", lw=2))
    ax.set_xlim(-25, CL + 25); ax.set_ylim(-48, CW + 25); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(title, fontsize=12, weight="bold")
    ax.annotate("", (0, -14), (CL, -14), arrowprops=dict(arrowstyle="<->"))
    ax.text(CL/2, -24, "301.6 mm inside (11-7/8 in)", ha="center", fontsize=8)
    ax.annotate("", (-12, 0), (-12, CW), arrowprops=dict(arrowstyle="<->"))
    ax.text(-18, CW/2, "228.6 mm (9 in)", va="center", rotation=90, fontsize=8)

def rect(ax, x, y, w, h, fc, label, ec="black", fs=8, ls="-"):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=1.2, ls=ls))
    if label: ax.text(x + w/2, y + h/2, label, ha="center", va="center", fontsize=fs)

# ---- Base layout ----
fig, ax = plt.subplots(figsize=(8, 6.2))
case(ax, "APACHE 2800 base: keyboard, battery cradle, storage (top view, to scale)")
kw, kd = 284.8, 121.61
kx = (CL - kw)/2; ky = 6
rect(ax, kx - 7, ky - 3, kw + 14, kd + 6, "#cfe2f3", "")
rect(ax, kx, ky, kw, kd, "#ffffff", "Official keyboard\n284.8 x 121.6 mm")
rect(ax, kx - 7, ky - 3, 28, kd + 6, "#9fc5e8", "", fs=6)
rect(ax, kx + kw + 7 - 28, ky - 3, 28, kd + 6, "#9fc5e8", "", fs=6)
ax.text(kx - 7 + 14, ky + kd + 8, "end cap", ha="center", fontsize=7)
ax.text(kx + kw + 7 - 14, ky + kd + 8, "end cap", ha="center", fontsize=7)
# battery cradle behind keyboard
bl, bw = 110.0, 61.0
bx = 14; by = ky + kd + 22
rect(ax, bx, by, bl, bw, "#f9cb9c", "Battery cradle\n(PiPower 5 pack)\n110 x 61 mm")
# storage area
sx = bx + bl + 12; sw = CL - 14 - sx
rect(ax, sx, by, sw, bw, "#d9ead3", "Storage: breadboard,\njumpers, parts, cables,\npower supply (in foam)")
ax.text(CL/2, CW + 12, "Keyboard zone depth ~128 mm; ~95 mm left behind it for battery + storage", ha="center", fontsize=8)
fig.tight_layout(); fig.savefig(f"{OUT}/layout_base.png", dpi=150); plt.close(fig)

# ---- Lid layout ----
fig, ax = plt.subplots(figsize=(8, 6.2))
case(ax, "APACHE 2800 lid: screen plate (top view, to scale)")
tl, tw = 202.5, 133.4
tx = (CL - tl)/2; ty = (CW - tw)/2
rect(ax, tx, ty, tl, tw, "#cfe2f3", "")
rect(ax, tx + (tl-189.32)/2, ty + (tw-120.24)/2, 189.32, 120.24, "#ffffff", "7\" Touch Display 2\n189.3 x 120.2 mm\n(Pi 5 + PiPower 5 HAT behind)")
ax.text(CL/2, CW + 12, "Screen plate 202.5 x 133.4 mm, ~37 mm deep incl. bezel", ha="center", fontsize=8)
ax.text(CL/2, -34, "Lid depth is NOT published. If the lid is too shallow, the screen plate rides on top of the keyboard when closed.", ha="center", fontsize=7.5, color="#990000")
fig.tight_layout(); fig.savefig(f"{OUT}/layout_lid.png", dpi=150); plt.close(fig)

# ---- Depth stack side view ----
fig, ax = plt.subplots(figsize=(8, 4.2))
ax.add_patch(Rectangle((0, 0), CL, 134.9, fc="#f2f2f2", ec="black", lw=2))
# unknown split: show keyboard at bottom, screen plate above
rect(ax, (CL-kw)/2, 2, kw, 3, "#9fc5e8", "", fs=6)
rect(ax, (CL-kw)/2, 5, kw, 20.34, "#ffffff", "keyboard 20.3 mm", fs=8)
sp_h = 2.4 + 32 + 2.4
rect(ax, (CL-tl)/2, 134.9 - 2 - sp_h, tl, sp_h, "#cfe2f3", "screen plate + Pi 5 + HAT\n~36.8 mm", fs=8)
ax.plot([0, CL], [95.25, 95.25], ls="--", color="#990000")
ax.text(CL - 4, 97, "lid/base split: NOT published (shown dashed at an assumed position)", ha="right", fontsize=7.5, color="#990000")
ax.annotate("", (CL + 10, 0), (CL + 10, 134.9), arrowprops=dict(arrowstyle="<->"))
ax.text(CL + 14, 134.9/2, "134.9 mm\ntotal depth", va="center", fontsize=8)
ax.set_xlim(-10, CL + 50); ax.set_ylim(-12, 150); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Side view, lid closed: keyboard in base, screen plate in lid (to scale)", fontsize=12, weight="bold")
fig.tight_layout(); fig.savefig(f"{OUT}/layout_side.png", dpi=150); plt.close(fig)
print("ok")
