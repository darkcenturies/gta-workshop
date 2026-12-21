"""Offline checks for a repeated wall course, individual UV islands and registered views."""

import numpy as np


def course_v(heights, upper, lower, row, size):
    """Unwrapped V coordinates. Two measured ledges are one repeat apart.

    Use a top-down raster, a zero-based bright row and a Z-up model.
    Pass intermediate vertices too. Wrapping before interpolation breaks the band.
    """
    if type(size) is not int or type(row) is not int or not 0 <= row < size:
        raise ValueError("Choose a texel row within the raster")
    z = np.asarray(heights, dtype=float)
    if not np.isfinite([upper, lower]).all() or upper <= lower or not np.isfinite(z).all():
        raise ValueError("Use finite heights and distinct ledges in descending order")
    return (row + 0.5) / size + (upper - z) / (upper - lower)


def _overlap(a, b, tol):
    # Separating axes for two convex triangles, including opposite winding.
    for tri in (a, b):
        edges = np.roll(tri, -1, axis=0) - tri
        axes = edges[:, ::-1] * [-1, 1]
        axes /= np.linalg.norm(axes, axis=1)[:, None]
        u, v = a @ axes.T, b @ axes.T
        width = np.minimum(u.max(0), v.max(0)) - np.maximum(u.min(0), v.min(0))
        if (width <= tol).any():
            return False
    return True


def check_pane(triangles, rect, *, tol=1e-6):
    """Validate one rectangular UV island. Return its fraction of the intended area.

    Compare in unit-rectangle coordinates. Tolerance applies to bounds, pairwise
    penetration and area error. Use small groups, as pair testing is quadratic.
    """
    t = np.asarray(triangles, dtype=float)
    bounds = np.asarray(rect, dtype=float)
    if (t.ndim != 3 or t.shape[1:] != (3, 2) or not len(t)
            or bounds.shape != (4,) or not np.isfinite(bounds).all()
            or not np.isfinite(t).all() or not 0 <= tol < 1):
        raise ValueError("Expected finite UV triangles, rectangle and fractional tolerance")
    span = bounds[2:] - bounds[:2]
    if (span <= 0).any():
        raise ValueError("Empty rectangle")
    t = (t - bounds[:2]) / span
    if t.min() < -tol or t.max() > 1 + tol:
        raise ValueError("UV outside intended rectangle")
    a, b = t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]
    areas = abs(a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]) / 2
    if (areas == 0).any():
        raise ValueError("Collapsed UV triangle")
    for i, face in enumerate(t):
        if any(_overlap(face, other, tol) for other in t[:i]):
            raise ValueError("Overlapping UV triangles")
    fraction = float(areas.sum())
    if abs(fraction - 1) > tol:
        raise ValueError("Incomplete or excess UV coverage")
    return fraction


def block_errors(reference, candidate, mask, sizes=(1, 2, 5)):
    """Mean absolute error between RGB block means, with complete mask coverage."""
    left, right, keep = map(np.asarray, (reference, candidate, mask))
    if (left.ndim != 3 or left.shape[2] != 3 or left.shape != right.shape
            or left.dtype != np.uint8 or right.dtype != np.uint8
            or keep.dtype != bool or keep.shape != left.shape[:2]):
        raise ValueError("Use matching H x W x 3 uint8 RGB views and an H x W boolean mask")

    def integral(a):
        return np.pad(a.cumsum(0, dtype=np.int64).cumsum(1), ((1, 0), (1, 0), (0, 0)))

    def sums(ii, k):
        return ii[k:, k:] - ii[:-k, k:] - ii[k:, :-k] + ii[:-k, :-k]

    delta = integral(left.astype(np.int16) - right)
    valid = integral(keep[:, :, None])
    report = {}
    for k in sizes:
        if type(k) is not int or not 1 <= k <= min(keep.shape):
            raise ValueError("Invalid square size")
        use = sums(valid, k)[:, :, 0] == k * k
        count = int(use.sum())
        error = float(np.abs(sums(delta, k)[use]).mean() / (k * k)) if count else None
        report[k] = {"count": count, "mae": error}
    return report
