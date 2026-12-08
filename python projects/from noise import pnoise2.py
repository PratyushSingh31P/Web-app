from perlin_noise import PerlinNoise
import numpy as np
import matplotlib.pyplot as plt

width, height = 200, 200
noise = PerlinNoise(octaves=6, seed=1)

world = np.zeros((width, height))
for i in range(width):
    for j in range(height):
        world[i][j] = noise([i/width, j/height])

plt.imshow(world, cmap='terrain')
plt.show()

from scipy.ndimage import gaussian_gradient_magnitude
shadows = gaussian_gradient_magnitude(world, sigma=1)
plt.imshow(colors * (1 - shadows[..., None] * 0.5))
