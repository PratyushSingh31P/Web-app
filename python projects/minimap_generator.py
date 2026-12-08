from perlin_noise import PerlinNoise
import numpy as np
import matplotlib.pyplot as plt

# Set up world dimensions
width, height = 200, 200

# Create the Perlin noise generator
noise = PerlinNoise(octaves=6, seed=1)

# Generate a 2D world
world = np.zeros((width, height))
for i in range(width):
    for j in range(height):
        world[i][j] = noise([i / width, j / height])

# Visualize it
plt.imshow(world, cmap='terrain')
plt.title("Procedural Mini Map")
plt.colorbar()
plt.show()
#set the world to distruction