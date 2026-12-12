
import random

def make_tiles(cols, rows, cell, grout):
    """Masonry: each row carries a few different tile widths, so the floor is
    a laid pattern instead of a uniform matrix. Deterministic."""
    rng = random.Random(2812)
    widths = [1, 1, 2, 2, 3]
    out = []
    y = 0
    for r in range(rows):
        h = cell * (2 if (r % 5 == 4 and r < rows - 1) else 1)
        if y + h > rows * cell:
            h = cell
        x = 0
        while x < cols * cell:
            w = cell * rng.choice(widths)
            if x + w > cols * cell:
                w = cols * cell - x
            if w < cell:
                w = cell
            out.append(dict(x=x + grout, y=y + grout,
                            w=w - grout * 2, h=h - grout * 2,
                            miss=rng.random() < 0.05,
                            chip=rng.random() < 0.18))
            x += w
        y += h
    return out
