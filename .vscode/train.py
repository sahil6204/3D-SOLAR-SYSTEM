import matplotlib.animation as animation
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

# 1. Set up dark space canvas
fig, ax = plt.subplots(figsize=(11, 5.5), facecolor="black")
ax.set_facecolor("#030510")
ax.set_xlim(0, 100)
ax.set_ylim(0, 50)
ax.set_aspect("equal")
ax.axis("off")

# 2. Background stars and a distant planet
rng = np.random.default_rng(42)
star_x = rng.uniform(0, 100, 130)
star_y = rng.uniform(0, 50, 130)
star_sizes = rng.uniform(2, 22, 130)
stars = ax.scatter(
    star_x, star_y, s=star_sizes, color="white", alpha=0.85, zorder=1
)

# Distant planet + ring
planet = patches.Circle((82, 38), radius=5.5, color="#3b4cca", zorder=2)
ring = patches.Ellipse(
    (82, 38),
    width=17,
    height=3.2,
    angle=-18,
    fill=False,
    edgecolor="#9aa7ff",
    linewidth=2.2,
    zorder=3,
)
ax.add_patch(planet)
ax.add_patch(ring)

# 3. Glowing energy track
track_y = 14
x_track = [0, 100]
ax.plot(x_track, [track_y, track_y], color="#00f0ff", linewidth=2.5, zorder=4)
ax.plot(
    x_track,
    [track_y - 0.6, track_y - 0.6],
    color="#0066ff",
    linewidth=5,
    alpha=0.25,
    zorder=3,
)

# 4. Build the space train components
num_cars = 3
car_w, car_h = 11, 4.2
gap = 1.5
engine_w = 13

# Thruster flame
thruster = patches.Polygon(
    [[0, 0], [0, 0], [0, 0]], closed=True, color="#ff6a00", alpha=0.9, zorder=5
)
ax.add_patch(thruster)

# Passenger cars
cars = []
windows = []
for _ in range(num_cars):
    body = patches.FancyBboxPatch(
        (0, track_y + 1.2),
        car_w,
        car_h,
        boxstyle="round,pad=0.2,rounding_size=0.8",
        facecolor="#1e293b",
        edgecolor="#38bdf8",
        linewidth=1.5,
        zorder=6,
    )
    win = patches.Rectangle(
        (0, track_y + 2.8), car_w - 2.4, 1.3, color="#fef08a", zorder=7
    )
    ax.add_patch(body)
    ax.add_patch(win)
    cars.append(body)
    windows.append(win)

# Sleek locomotive engine (bullet nose)
engine = patches.Polygon(
    [[0, 0]] * 5,
    closed=True,
    facecolor="#0284c7",
    edgecolor="#7dd3fc",
    linewidth=1.8,
    zorder=6,
)
cockpit = patches.Polygon(
    [[0, 0]] * 4, closed=True, facecolor="#e0f2fe", zorder=7
)
headlight = patches.Polygon(
    [[0, 0]] * 3, closed=True, color="#fef9c3", alpha=0.22, zorder=4
)
ax.add_patch(engine)
ax.add_patch(cockpit)
ax.add_patch(headlight)

# Hover glow pads under each car + engine
pads = []
for _ in range(num_cars + 1):
    pad = patches.Ellipse(
        (0, track_y + 0.5), width=5, height=0.8, color="#22d3ee", alpha=0.8, zorder=5
    )
    ax.add_patch(pad)
    pads.append(pad)

total_len = num_cars * (car_w + gap) + engine_w


# 5. Animation update function
def update(frame):
    speed = 0.75
    tail_x = ((frame * speed) % (100 + total_len + 15)) - total_len - 5
    hover_bob = 0.25 * np.sin(frame * 0.2)
    base_y = track_y + 1.2 + hover_bob

    # Update thruster flame flicker
    flame_len = rng.uniform(3.5, 6.5)
    thruster.set_xy(
        [
            [tail_x, base_y + 1.0],
            [tail_x - flame_len, base_y + car_h / 2],
            [tail_x, base_y + car_h - 1.0],
        ]
    )

    # Update passenger cars
    curr_x = tail_x
    for i in range(num_cars):
        cars[i].set_xy((curr_x, base_y))
        windows[i].set_xy((curr_x + 1.2, base_y + 1.8))
        pads[i].center = (curr_x + car_w / 2, track_y + 0.5)
        curr_x += car_w + gap

    # Update bullet engine
    eng_x = curr_x
    engine.set_xy(
        [
            [eng_x, base_y],
            [eng_x + engine_w - 3.5, base_y],
            [eng_x + engine_w + 1.5, base_y + 1.5],
            [eng_x + engine_w - 4.0, base_y + car_h + 0.6],
            [eng_x, base_y + car_h + 0.6],
        ]
    )
    cockpit.set_xy(
        [
            [eng_x + engine_w - 5.2, base_y + 2.3],
            [eng_x + engine_w - 1.2, base_y + 2.1],
            [eng_x + engine_w - 3.6, base_y + car_h + 0.1],
            [eng_x + engine_w - 5.2, base_y + car_h + 0.1],
        ]
    )
    headlight.set_xy(
        [
            [eng_x + engine_w + 1.2, base_y + 1.5],
            [eng_x + engine_w + 22, base_y - 2.0],
            [eng_x + engine_w + 22, base_y + 5.0],
        ]
    )
    pads[-1].center = (eng_x + engine_w / 2, track_y + 0.5)

    # Subtle star twinkle (scalar float alpha)
    twinkle = 0.65 + 0.35 * np.abs(np.sin(frame * 0.1))
    stars.set_alpha(float(twinkle))

    return [thruster, engine, cockpit, headlight, stars, *cars, *windows, *pads]


ani = animation.FuncAnimation(fig, update, frames=400, interval=30, blit=False)
plt.tight_layout()
plt.show()
