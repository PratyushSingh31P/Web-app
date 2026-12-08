# monaco_circuit_map.py
# Stylized Monaco city circuit on a Perlin-noise generated mini map
from perlin_noise import PerlinNoise
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
import random

# -----------------------
# Configuration
# -----------------------
WIDTH, HEIGHT = 600, 400        # image size in pixels
OCTAVES = 6
SEED = 1234                     # change or randomize for new maps
TRACK_COLOR = "#f7d358"         # gold/yellow for track
TRACK_WIDTH = 6
GLOW_WIDTH = 16
START_MARKER_COLOR = "#ff3b30"  # red for start/finish
PIT_MARKER_COLOR = "#2ecc71"    # green for pit
BG_BRIGHTNESS = 1.0

# -----------------------
# Generate Perlin heightmap
# -----------------------
noise = PerlinNoise(octaves=OCTAVES, seed=SEED)
world = np.zeros((HEIGHT, WIDTH))   # note: rows = height, cols = width
for y in range(HEIGHT):
    for x in range(WIDTH):
        world[y, x] = noise([x / WIDTH, y / HEIGHT])

# normalize to 0..1
world = (world - world.min()) / (world.max() - world.min())

# -----------------------
# Color map (landscape)
# -----------------------
colors = np.zeros((HEIGHT, WIDTH, 3))
for y in range(HEIGHT):
    for x in range(WIDTH):
        v = world[y, x]
        # water
        if v < 0.35:
            # deeper water for lower values
            t = (v - 0.0) / 0.35
            colors[y, x] = [0.02 * (1 - t), 0.05 * (1 - t), 0.3 + 0.5 * t]
        # coast / beach
        elif v < 0.42:
            colors[y, x] = [0.92, 0.82, 0.55]
        # light urban / sand (Monaco has lots of building)
        elif v < 0.55:
            colors[y, x] = [0.86, 0.86, 0.86]  # light gray - buildings
        # vegetation / parks
        elif v < 0.75:
            colors[y, x] = [0.12, 0.55, 0.15]
        # rocky / hills
        else:
            colors[y, x] = [0.45, 0.42, 0.38]

# Slight brightness tweak
colors = np.clip(colors * BG_BRIGHTNESS, 0, 1)

# -----------------------
# Track outline (approximate Monaco street circuit as normalized points)
# These points are hand-fit around central-right part of the image to mimic layout.
# Format: list of (x_frac, y_frac) in 0..1 relative to WIDTH/HEIGHT
# -----------------------
track_points_norm = [
    (0.62, 0.40), (0.63, 0.45), (0.65, 0.50), (0.68, 0.52), (0.71, 0.53), # loop rising
    (0.74, 0.51), (0.76, 0.48), (0.76, 0.44), (0.75, 0.40), (0.73, 0.38),
    (0.70, 0.36), (0.67, 0.35), (0.64, 0.34), (0.61, 0.33), (0.58, 0.34),
    (0.56, 0.36), (0.55, 0.39), (0.54, 0.42), (0.54, 0.45), (0.55, 0.48),
    (0.56, 0.50), (0.58, 0.51), (0.60, 0.50), (0.61, 0.48), (0.62, 0.45),
    (0.62, 0.42)  # back near start -> closed loop
]

# Convert normalized points to pixel coordinates
track_xy = [(int(x * (WIDTH - 1)), int(y * (HEIGHT - 1))) for x, y in track_points_norm]

# Slight random jitter to look more natural (optional)
def jitter(points, px=0.5):
    out = []
    for (x, y) in points:
        jx = x + random.uniform(-px, px)
        jy = y + random.uniform(-px, px)
        out.append((jx, jy))
    return out

track_xy = jitter(track_xy, px=0.8)

# Separate lists
tx = [p[0] for p in track_xy]
ty = [p[1] for p in track_xy]

# -----------------------
# Plotting
# -----------------------
fig, ax = plt.subplots(figsize=(12, 8), dpi=80)

# show map (flip origin=upper so coordinates align - already used y-major indexing)
ax.imshow(colors, origin='upper', extent=(0, WIDTH, HEIGHT, 0))

# draw glow (broad semi-transparent line for outer glow)
ax.plot(tx, ty, linewidth=GLOW_WIDTH, solid_capstyle='round',
        color=TRACK_COLOR, alpha=0.18, zorder=3,
        path_effects=[pe.withStroke(linewidth=GLOW_WIDTH, foreground=TRACK_COLOR, alpha=0.12)])

# draw track centerline
ax.plot(tx, ty, linewidth=TRACK_WIDTH, color=TRACK_COLOR, solid_capstyle='round', zorder=4,
        path_effects=[pe.Stroke(linewidth=TRACK_WIDTH+2, foreground="black", alpha=0.6), pe.Normal()])

# add a painted track stripe (white dashed or inner line)
ax.plot(tx, ty, linewidth=2, color='white', linestyle=(0, (5, 6)), zorder=5, alpha=0.85)

# mark Start/Finish near one end of the point list
start_idx = 0
sx, sy = tx[start_idx], ty[start_idx]
ax.scatter([sx], [sy], s=140, color=START_MARKER_COLOR, edgecolors='white', linewidths=1.5, zorder=6)
ax.text(sx+8, sy-8, "Start/Finish", color='white', fontsize=10, weight='bold', zorder=7)

# mark a Pit area roughly nearby
pit_x, pit_y = tx[int(len(tx)*0.08)], ty[int(len(ty)*0.08)]
ax.scatter([pit_x], [pit_y], s=80, color=PIT_MARKER_COLOR, edgecolors='black', linewidths=1.2, zorder=6)
ax.text(pit_x+6, pit_y+10, "Pit", color='black', fontsize=9, weight='bold', zorder=7)

# add harbor marker (Monaco harbor is by track) as little blue rectangle
harbor_x, harbor_y = int(WIDTH*0.75), int(HEIGHT*0.55)
ax.add_patch(plt.Rectangle((harbor_x-18, harbor_y-6), 36, 12, color="#2a6fbd", alpha=0.9, zorder=2))
ax.text(harbor_x+22, harbor_y+2, "Harbor", color='white', fontsize=9, zorder=3)

# cosmetic
ax.set_xlim(0, WIDTH)
ax.set_ylim(HEIGHT, 0)
ax.axis('off')
ax.set_title("Stylized Monaco City Circuit — Overlay on Procedural Mini Map", fontsize=14, weight='bold')

# save and show
plt.tight_layout()
plt.savefig("monaco_circuit_map.png", dpi=150, bbox_inches='tight', pad_inches=0.2)
plt.show()
