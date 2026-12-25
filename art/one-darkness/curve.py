"""How much light becomes how light. Near a flame the light is a hundred times what reaches the far wall, and a
picture has no such range. The dim end is a power of the light (0.62); the bright end bends over and never clips.
1 is the light on the canvas three quarters of a metre from the flame, half turned to it; 0 is none."""
import numpy as np
G, P = 0.85, 4.0      # steeper than at-the-easel: the far wall is let go


def tone(lit):
    y = np.maximum(np.asarray(lit, np.float32), 0) ** G
    return np.clip(y / (1 + y ** P) ** (1 / P), 0, 1)
