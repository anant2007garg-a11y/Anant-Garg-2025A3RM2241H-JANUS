# 1) Importing Modules
import csv
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# 2) Defining the moving average function (for smoothing pressure data)
def moving_average(data, window_size=5):
    """Smooth data using simple moving average."""
    smoothed = []
    for i in range(len(data)):
        start = max(0, i - window_size // 2)
        end = min(len(data), i + window_size // 2 + 1)
        smoothed.append(sum(data[start:end]) / (end - start))
    return smoothed

# 3) Reading raw pressure data and converting it to altitude
pressures = []
altitudes_raw = []
indices = []

with open(r"C:\Users\Dell\Downloads\RawData.csv", "r") as infile:
    reader = csv.reader(infile)
    next(reader)  # skip header
    for idx, row in enumerate(reader):
        pressure = float(row[0])  # assuming pressure is 1st column
        altitude = 44330 * (1 - (pressure / 101325) ** 0.1903)
        pressures.append(pressure)
        altitudes_raw.append(altitude)
        indices.append(idx)

# 4) Smooth altitude using the defined function
altitudes_smooth = moving_average(altitudes_raw, window_size=7)

# 5) Calculatating velocity
vel_raw, vel_smooth, vel_times = [], [], []
for i in range(1, len(indices)):
    dt = indices[i] - indices[i-1]
    dh_raw = altitudes_raw[i] - altitudes_raw[i-1]
    dh_smooth = altitudes_smooth[i] - altitudes_smooth[i-1]

    vel_raw.append(dh_raw / dt)
    vel_smooth.append(dh_smooth / dt)
    vel_times.append(indices[i])

# 6)Setup plot with 2 subplots
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10,8))

# Altitude plot
line1_raw, = ax1.plot([], [], 'r--', label="Raw Altitude")
line1_smooth, = ax1.plot([], [], 'g-', label="Smoothed Altitude")
ax1.set_title("Altitude vs Time (Animated)")
ax1.set_xlabel("Time (Index)")
ax1.set_ylabel("Altitude (m)")
ax1.grid(True)
ax1.legend()

# Velocity plot
line2_raw, = ax2.plot([], [], 'orange', linestyle="--", label="Raw Velocity")
line2_smooth, = ax2.plot([], [], 'b-', label="Smoothed Velocity")
ax2.set_title("Velocity vs Time (Animated)")
ax2.set_xlabel("Time (Index)")
ax2.set_ylabel("Velocity (m/s)")
ax2.grid(True)
ax2.legend()

# 7) Init function (To show the raw and smoothed data altogether)
def init():
    line1_raw.set_data([], [])
    line1_smooth.set_data([], [])
    line2_raw.set_data([], [])
    line2_smooth.set_data([], [])
    return line1_raw, line1_smooth, line2_raw, line2_smooth

# 8) Update function (Animation)
def update(frame):
    # Altitude
    line1_raw.set_data(indices[:frame], altitudes_raw[:frame])
    line1_smooth.set_data(indices[:frame], altitudes_smooth[:frame])
    ax1.set_xlim(0, max(indices))
    ax1.set_ylim(min(altitudes_raw), max(altitudes_raw))

    # Velocity
    line2_raw.set_data(vel_times[:frame], vel_raw[:frame])
    line2_smooth.set_data(vel_times[:frame], vel_smooth[:frame])
    ax2.set_xlim(0, max(vel_times))
    ax2.set_ylim(min(vel_raw), max(vel_raw))

    return line1_raw, line1_smooth, line2_raw, line2_smooth

# 9) Animate (loop continuously)
ani = animation.FuncAnimation(
    fig, update, frames=len(indices), init_func=init,
    blit=True, interval=100, repeat=True
)

plt.tight_layout()
plt.show()