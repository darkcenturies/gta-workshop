"""An orthographic trace with explicit lateral depth constraints."""

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Trace:
    """Angles in radians. Scale in pixels per model unit. Image Y points down."""

    yaw: float
    pitch: float
    scale: float
    cx: float
    cy: float

    def __post_init__(self):
        if not all(math.isfinite(x) for x in vars(self).values()) or self.scale <= 0:
            raise ValueError("Expected finite camera parameters and positive scale")
        if min(abs(self.right[1]), abs(self.up[2])) < 1e-8:
            raise ValueError("Cannot solve this camera with a fixed X coordinate")

    @property
    def right(self):
        return math.cos(self.yaw), math.sin(self.yaw), 0.

    @property
    def up(self):
        return (-math.sin(self.yaw) * math.sin(self.pitch),
                math.cos(self.yaw) * math.sin(self.pitch), math.cos(self.pitch))

    def point(self, px, py, x):
        """Constrain X by hand. A projection alone cannot recover it."""
        y = ((px - self.cx) / self.scale - self.right[0] * x) / self.right[1]
        z = ((self.cy - py) / self.scale - self.up[0] * x - self.up[1] * y) / self.up[2]
        return x, y, z

    def project(self, point):
        def dot(axis):
            return sum(a * b for a, b in zip(axis, point, strict=True))
        return self.cx + self.scale * dot(self.right), self.cy - self.scale * dot(self.up)
