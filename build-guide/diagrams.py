import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch, FancyArrowPatch, Circle
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
os.makedirs(OUT, exist_ok=True)

def box(ax, x, y, w, h, fc, label, fs=9, ec="black"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc=fc, ec=ec, lw=1.2))
    ax.text(x + w/2, y + h/2, label, ha="center", va="center", fontsize=fs)

# 1. Screen plate stack (side view, exploded)
fig, ax = plt.subplots(figsize=(8, 4.6))
layers = [("Screen bezel (printed front frame)", "#9fc5e8", 0.25),
          ("7\" Touch Display 2, face toward the bezel", "#ffffff", 0.45),
          ("Raspberry Pi 5 (mounted on the back of the display)", "#b6d7a8", 0.45),
          ("PiPower 5 HAT (on the Pi's GPIO pins)", "#f9cb9c", 0.4),
          ("Screen tray (printed back)", "#9fc5e8", 0.6)]
y = 5.2
for i, (lab, c, h) in enumerate(layers):
    box(ax, 1.2, y, 6.2, h, c, lab)
    ax.text(0.9, y + h/2, str(i+1), ha="right", va="center", fontsize=10, weight="bold")
    y -= h + 0.45
for yy in [5.0, 4.1, 3.2, 2.3]:
    pass
ax.annotate("", (7.9, 0.3), (7.9, 5.6), arrowprops=dict(arrowstyle="->", lw=1.5))
ax.text(8.05, 3.0, "stack\nfront to back", va="center", fontsize=8)
ax.set_xlim(0, 9.5); ax.set_ylim(-0.2, 5.8); ax.axis("off")
ax.set_title("Diagram 1. Screen plate stack (side view, exploded)", fontsize=12, weight="bold")
fig.tight_layout(); fig.savefig(f"{OUT}/d1_screen_stack.png", dpi=150); plt.close(fig)

# 2. Power and cable connections
fig, ax = plt.subplots(figsize=(8.5, 5))
box(ax, 0.3, 3.4, 2.4, 1.2, "#ffffff", "45W USB-C\npower supply\n(wall)")
box(ax, 3.6, 3.2, 2.6, 1.6, "#f9cb9c", "PiPower 5 HAT\nUSB-C input\n5V/5A out")
box(ax, 3.6, 0.6, 2.6, 1.3, "#fce5cd", "PiPower 5\nbattery pack\n(in cradle)")
box(ax, 7.0, 3.2, 2.4, 1.6, "#b6d7a8", "Raspberry\nPi 5")
box(ax, 7.0, 0.6, 2.4, 1.3, "#ffffff", "Touch\nDisplay 2")
def arrow(a, b, label, dy=0.15, color="black"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=14, lw=1.4, color=color))
    ax.text((a[0]+b[0])/2, (a[1]+b[1])/2 + dy, label, ha="center", fontsize=8, color=color)
arrow((2.7, 4.0), (3.6, 4.0), "USB-C", 0.2)
arrow((4.9, 3.2), (4.9, 1.9), "", 0)
ax.text(5.05, 2.5, "battery cable", fontsize=8, va="center")
arrow((6.2, 4.0), (7.0, 4.0), "GPIO\nheader", 0.35)
arrow((8.2, 3.2), (8.2, 1.9), "", 0)
ax.text(8.35, 2.55, "ribbon cable\n(display data)", fontsize=8, va="center")
ax.add_patch(FancyArrowPatch((7.0, 1.5), (6.2, 3.3), arrowstyle="-|>", mutation_scale=14, lw=1.4, color="#990000", connectionstyle="arc3,rad=-0.3"))
ax.text(7.3, 2.3, "display power cable\nto HAT pass-through pins", fontsize=7.5, color="#990000", ha="center")
box(ax, 0.3, 0.6, 2.4, 1.0, "#cfe2f3", "Keyboard\n(USB)")
ax.plot([1.5, 1.5], [1.6, 2.75], lw=1.2, color="#1f4e79", ls="--")
ax.plot([1.5, 8.9], [2.75, 2.75], lw=1.2, color="#1f4e79", ls="--")
ax.add_patch(FancyArrowPatch((8.9, 2.75), (8.9, 3.2), arrowstyle="-|>", mutation_scale=14, lw=1.2, color="#1f4e79", ls="--"))
ax.text(1.62, 2.2, "USB cable", fontsize=8, color="#1f4e79")
ax.set_xlim(0, 9.8); ax.set_ylim(0.2, 5.2); ax.axis("off")
ax.set_title("Diagram 2. How power and cables connect (adult checks the red cable)", fontsize=12, weight="bold")
fig.tight_layout(); fig.savefig(f"{OUT}/d2_connections.png", dpi=150); plt.close(fig)

# 3. Breadboard wiring for LED + button
fig, ax = plt.subplots(figsize=(8.5, 5.2))
# breadboard
ax.add_patch(Rectangle((2.6, 0.4), 5.6, 4.4, fc="#f7f7f7", ec="black"))
for r in range(10):
    for c in range(5):
        ax.add_patch(Circle((3.0 + c*0.3, 0.8 + r*0.4), 0.06, fc="#666666"))
        ax.add_patch(Circle((5.4 + c*0.3, 0.8 + r*0.4), 0.06, fc="#666666"))
ax.plot([2.8, 2.8], [0.6, 4.6], color="red", lw=2); ax.plot([8.0, 8.0], [0.6, 4.6], color="blue", lw=2)
ax.text(2.8, 4.7, "+", color="red", ha="center", fontsize=9); ax.text(8.0, 4.7, "-", color="blue", ha="center", fontsize=9)
# Pi GPIO block
box(ax, 0.2, 1.2, 1.7, 3.0, "#b6d7a8", "Pi 5 GPIO\n(on PiPower 5\npass-through\nheader)")
pins = {"GPIO 17": 3.6, "GND": 2.8, "GPIO 27": 2.0}
for k, yy in pins.items():
    ax.text(2.12, yy + 0.17, k, ha="left", va="center", fontsize=7.5, bbox=dict(fc="white", ec="none", pad=0.5))
# LED
ax.add_patch(Circle((3.6, 3.6), 0.22, fc="#ea9999", ec="red"))
ax.text(3.6, 3.22, "LED", ha="center", va="center", fontsize=8, bbox=dict(fc="white", ec="none", pad=0.5))
# resistor
ax.add_patch(Rectangle((4.3, 3.45), 0.8, 0.3, fc="#ffe599", ec="black"))
ax.text(4.7, 3.95, "330 ohm", ha="center", fontsize=8)
# button
ax.add_patch(Rectangle((5.8, 1.7), 0.7, 0.6, fc="#cccccc", ec="black"))
ax.text(6.15, 1.45, "button", ha="center", fontsize=8)
# wires
ax.plot([1.9, 3.4], [3.6, 3.6], color="orange", lw=2)              # GPIO17 to LED row
ax.plot([3.8, 4.3], [3.6, 3.6], color="black", lw=1.5)
ax.plot([5.1, 8.0], [3.6, 3.6], color="black", lw=1.5)              # resistor to - rail
ax.plot([1.9, 5.8], [2.0, 2.0], color="purple", lw=2)               # GPIO27 to button
ax.plot([6.5, 8.0], [2.0, 2.0], color="black", lw=1.5)              # button to - rail
ax.plot([1.9, 8.0], [2.8, 2.8], color="blue", lw=2, ls=":")         # GND to - rail
ax.text(4.9, 2.92, "GND to blue (-) rail", fontsize=7.5, color="blue", ha="center")
ax.set_xlim(0, 8.6); ax.set_ylim(0.2, 5.0); ax.axis("off")
ax.set_title("Diagram 3. Breadboard wiring: LED on GPIO 17, button on GPIO 27 (sketch, not to scale)", fontsize=11, weight="bold")
fig.tight_layout(); fig.savefig(f"{OUT}/d3_breadboard.png", dpi=150); plt.close(fig)
print("ok")
