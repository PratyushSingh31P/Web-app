import numpy as np
import matplotlib.pyplot as plt

# Create a random complex plane
width, height = 1000, 1000
x = np.linspace(-2, 2, width)
y = np.linspace(-2, 2, height)
X, Y = np.meshgrid(x, y)
Z = X + 1j * Y

# Random fractal parameters
a = np.random.uniform(-1, 1)
b = np.random.uniform(-1, 1)
c = np.random.uniform(-1, 1)
d = np.random.uniform(-1, 1)

# Create a "crazy" iterative function
def fractal(Z, iterations=100):
    for i in range(iterations):
        Z = np.sin(a * Z**2) + np.cos(b * Z) - np.tan(c * np.abs(Z)) + d
    return np.angle(Z)

# Generate the fractal pattern
F = fractal(Z, iterations=50)

# Display it
plt.figure(figsize=(8, 8))
plt.imshow(F, cmap=random.choice(['inferno', 'plasma', 'viridis', 'twilight', 'magma', 'cividis']), extent=(-2, 2, -2, 2))
plt.axis("off")
plt.title("🔥 Random Fractal Madness 🔥", fontsize=16, color='white')
plt.show()
