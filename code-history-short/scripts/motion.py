"""Small, deterministic motion helpers. Coordinates are in the actor's local space."""
from math import cos, hypot, radians, sin, sqrt


def ease(t, start=0.0, end=1.0):
    """Smooth move followed by a real hold."""
    if end <= start:
        raise ValueError("Motion needs a positive duration")
    u = min(1.0, max(0.0, (t - start) / (end - start)))
    return u * u * (3 - 2 * u)


def tween(t, *keys):
    """Interpolate (seconds, value) poses, for example a dip, lift and settle."""
    for (a, first), (b, last) in zip(keys, keys[1:]):
        if t <= b:
            return first + (last - first) * ease(t, a, b)
    return keys[-1][1]


def anchor(point, origin, angle=0, scale=1):
    """Place a prop's local grip after SVG translate, rotate and uniform scale."""
    x, y = point
    c, s = cos(radians(angle)), sin(radians(angle))
    return origin[0] + scale * (x*c - y*s), origin[1] + scale * (x*s + y*c)


def joint(root, target, upper, lower, bend=1):
    """Solve elbow or knee from a pinned wrist or ankle. Bend selects the side."""
    dx, dy = target[0] - root[0], target[1] - root[1]
    distance = hypot(dx, dy)
    if min(upper, lower, distance) <= 0 or bend not in (-1, 1):
        raise ValueError("Invalid limb geometry or bend direction")
    if not abs(upper - lower) <= distance <= upper + lower:
        raise ValueError(f"Unreachable pose from {root} to {target} with lengths {upper}, {lower}")
    along = (upper**2 - lower**2 + distance**2) / (2 * distance)
    across = bend * sqrt(max(0, upper**2 - along**2))
    return (root[0] + (dx*along - dy*across) / distance,
            root[1] + (dy*along + dx*across) / distance)
