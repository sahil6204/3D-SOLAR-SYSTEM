import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# 1. User Inputs & Physics Setup
v0 = float(input("Enter initial velocity (m/s): "))
angle_deg = float(input("Enter the angle projection: "))
g = 9.81

theta = np.radians(angle_deg)
t_flight = (2 * v0 * np.sin(theta)) / g

# Generate 100 time steps from launch to landing
t = np.linspace(0, t_flight, 100)
x = v0 * np.cos(theta) * t
y = v0 * np.sin(theta) * t - 0.5 * g * t**2

# Key points
x_peak = (v0**2 * np.sin(2 * theta)) / (2 * g)
y_peak = (v0 * np.sin(theta))**2 / (2 * g)
x_land = x[-1]

# 2. Set up the Figure and Axes
fig, ax = plt.subplots(figsize=(8, 5))
ax.set_xlim(0, x_land * 1.1)
ax.set_ylim(0, y_peak * 1.25)  # Extra headroom so peak text doesn't clip
ax.set_xlabel("Distance (m)")
ax.set_ylabel("Height (m)")
ax.set_title(f"Projectile Motion (v0 = {v0} m/s, angle = {angle_deg}°)")
ax.grid(True, linestyle="--", alpha=0.5)

# Plot static markers (Launch, Peak, Landing)
ax.scatter([0], [0], color="green", zorder=5, label="Launch point")
ax.scatter([x_peak], [y_peak], color="blue", zorder=5, label="Peak")
ax.scatter([x_land], [0], color="purple", zorder=5, label="Landing point")

# Clean peak label shifted slightly upward
ax.annotate(
    f"({x_peak:.1f}, {y_peak:.1f})",
    xy=(x_peak, y_peak),
    xytext=(0, 8),
    textcoords="offset points",
    ha="center",
    va="bottom"
)

# 3. Initialize Animated Elements (Empty line for trail + dot for projectile)
trail, = ax.plot([], [], "r-", linewidth=2, label="Projectile Path")
projectile, = ax.plot([], [], "ro", markersize=8)

# Repositioned and resized legend
ax.legend(loc="upper right", fontsize="small", markerscale=0.8)

# 4. Animation Update Function
def update(frame):
    # Update trail up to current frame
    trail.set_data(x[:frame + 1], y[:frame + 1])
    # Update moving projectile dot position
    projectile.set_data([x[frame]], [y[frame]])
    return trail, projectile

# Run animation (interval=20 means 20ms between frames)
ani = FuncAnimation(fig, update, frames=len(t), interval=20, blit=True, repeat=True)

plt.tight_layout()
plt.show()

 