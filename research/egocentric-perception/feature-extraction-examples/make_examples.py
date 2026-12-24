"""Make the example pictures for index.html: each candidate visual feature
extracted from (a) a real simulator picture and (b) a small drawn scene whose
Range and movement are known exactly.  Run:  python3 make_examples.py
Needs numpy, scipy, PIL only.  Prints the numbers quoted on the page."""
import os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")
os.makedirs(OUT, exist_ok=True)
W, H, Y0, FLOOR_K, WALL_R = 320, 200, 88, 60.0, 4.0   # drawn scene geometry
RAD_PER_PX = np.deg2rad(71.0) / W                     # 71 degree wide camera


# ---------- helpers ----------
def save(arr, name, scale=1):
    a = np.clip(arr, 0, 255).astype(np.uint8)
    im = Image.fromarray(a)
    if scale != 1:
        im = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
    im.save(os.path.join(OUT, name))
    return im


def norm(a):
    a = a - a.min()
    return 255 * a / (a.max() + 1e-9)


def signed(a, pos, neg, lim=None):
    """Signed map: zero is mid gray, positive fades to `pos`, negative to `neg`."""
    lim = lim or np.percentile(np.abs(a), 99) + 1e-9
    t = np.clip(a / lim, -1, 1)[..., None]
    g = np.full(a.shape + (3,), 110.0)
    return np.where(t > 0, g + t * (np.array(pos) - g), g - t * (np.array(neg) - g))


def hsv(h, s, v):
    i = np.floor(h * 6).astype(int) % 6
    f = h * 6 - np.floor(h * 6)
    p, q, t = v * (1 - s), v * (1 - f * s), v * (1 - (1 - f) * s)
    r = np.choose(i, [v, q, p, p, t, v])
    g = np.choose(i, [t, v, v, q, p, p])
    b = np.choose(i, [p, p, t, v, v, q])
    return 255 * np.stack([r, g, b], -1)


def opponent(rgb):
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    return (r + g + b) / 3, r - g, b - (r + g) / 2      # light-dark, red-green, blue-yellow


def gradients(lum, sigma):
    s = ndi.gaussian_filter(lum, sigma)
    return ndi.sobel(s, 1) / 8, ndi.sobel(s, 0) / 8


def dim(rgb, k=0.35):
    return rgb * k + 255 * (1 - k) * 0 + 40


# ---------- the drawn scene ----------
# rug stripes of uneven width (3 to 7 px): an even pattern would look the same
# after a shift of one period, and the shift could not be measured
RUG = np.repeat(np.arange(60) % 2 == 0, np.random.RandomState(1).randint(3, 8, 60))[:180]
def floor_row(r):
    return int(round(Y0 + FLOOR_K / r))


def scene(box_dx=0, cam_dx=0, ball_r=1.2, eye_k=0.0, gap=False):
    """Returns color (H,W,3) and Range in meters (H,W).  eye_k shifts every
    surface left by eye_k/Range pixels (the view from a second eye)."""
    rgb = np.zeros((H, W, 3))
    rng = np.zeros((H, W))
    yy, xx = np.mgrid[0:H, 0:W]
    floor_r = FLOOR_K / np.maximum(yy - Y0, 1e-6)
    is_floor = (yy > Y0) & (floor_r < WALL_R)
    rgb[:] = (150, 170, 190)
    rng[:] = WALL_R
    rgb[is_floor] = (200, 170, 120)
    rng[is_floor] = floor_r[is_floor]

    def off(r):
        return int(round(cam_dx - eye_k / r))

    for y in range(150, 195):                       # striped rug on the floor
        o = off(floor_r[y, 0])
        xs = np.arange(120 + o, 300 + o)
        xs = xs[(xs >= 0) & (xs < W)]
        rgb[y, xs] = np.where(RUG[xs - o - 120][:, None], (170, 60, 60), (230, 220, 200))

    ink = np.zeros((H, W), bool)                    # outlines drawn on the wall
    o = off(WALL_R)
    d = ImageDraw.Draw(Image.new("1", (W, H)))
    m = Image.new("1", (W, H))
    d = ImageDraw.Draw(m)
    d.rectangle([250 + o, 20, 300 + o, 60], outline=1, width=2)                    # closed
    d.line([(50 + o, 20), (20 + o, 20), (20 + o, 60), (50 + o, 60)], fill=1, width=2)  # open
    if gap:                                         # open the closed outline on its right side
        d.line([(300 + o, 30), (300 + o, 50)], fill=0, width=4)
    ink = np.array(m, bool)
    rgb[ink] = (40, 40, 40)

    def box(x0, x1, r, height, color):
        o = off(r)
        y1 = floor_row(r)
        sl = (slice(y1 - height, y1), slice(max(x0 + o, 0), min(x1 + o, W)))
        rgb[sl] = color
        rng[sl] = r
        return sl

    box(150, 190, 3.0, 30, (150, 170, 190))         # wall-colored box, 3 m
    sl = box(60 + box_dx, 130 + box_dx, 2.0, 60, (200, 40, 40))   # red box, 2 m
    y1 = floor_row(2.0)
    rgb[y1 - 37:y1 - 22, sl[1]] = (140, 25, 25)     # darker stripe
    rad = 22 * 1.2 / ball_r                         # blue ball, shaded
    cx, cy = 230 + off(ball_r), Y0 + FLOOR_K / ball_r - rad
    inside = (xx - cx) ** 2 + (yy - cy) ** 2 <= rad ** 2
    shade = 1.0 - 0.45 * np.hypot(xx - (cx - rad / 3), yy - (cy - rad / 3)) / (2 * rad)
    rgb[inside] = (np.array((60, 100, 235)) * shade[..., None])[inside]
    rng[inside] = ball_r
    return rgb, rng, ink


# ---------- flood: join neighbors with no jump ----------
def flood(channels, thresholds, relative=()):
    """channels: list of (H,W) arrays.  Two neighbors join when no channel
    jumps by more than its threshold (a fraction of the value if relative)."""
    h, w = channels[0].shape
    idx = np.arange(h * w).reshape(h, w)
    rows, cols = [], []
    for a_sl, b_sl in (((slice(None), slice(0, -1)), (slice(None), slice(1, None))),
                       ((slice(0, -1), slice(None)), (slice(1, None), slice(None)))):
        ok = np.ones(idx[a_sl].shape, bool)
        for i, (c, t) in enumerate(zip(channels, thresholds)):
            dlt = np.abs(c[a_sl] - c[b_sl])
            if i in relative:
                dlt = dlt / np.minimum(c[a_sl], c[b_sl])
            ok &= dlt <= t
        rows.append(idx[a_sl][ok])
        cols.append(idx[b_sl][ok])
    r, c = np.concatenate(rows), np.concatenate(cols)
    g = coo_matrix((np.ones(len(r)), (r, c)), shape=(h * w, h * w))
    _, lab = connected_components(g, directed=False)
    return lab.reshape(h, w)


def paint_fields(lab, rgb, min_px):
    n = lab.max() + 1
    cnt = np.bincount(lab.ravel(), minlength=n)
    mean = np.stack([np.bincount(lab.ravel(), rgb[..., k].ravel(), n) / cnt for k in range(3)], 1)
    rs = np.random.RandomState(4)
    rand = rs.randint(40, 256, (n, 3)).astype(float)
    small = cnt < min_px
    mean[small] = 0
    rand[small] = 0
    return mean[lab], rand[lab], int((~small).sum()), cnt


# ---------- block matching: how far did each patch shift ----------
def block_shift(a, b, block=8, search=10, only_x=False):
    """For each block of `a`, the (dx,dy) with a[y,x] ~ b[y+dy,x+dx].  Also
    says which blocks carry enough pattern to pin the shift down."""
    hb, wb = a.shape[0] // block, a.shape[1] // block
    best = np.full((hb, wb), np.inf)
    sh = np.zeros((hb, wb, 2), int)
    for dy in ([0] if only_x else range(-search, search + 1)):
        for dx in range(-search, search + 1):
            d = np.abs(a - np.roll(b, (-dy, -dx), (0, 1))).sum(-1)
            d = d[:hb * block, :wb * block].reshape(hb, block, wb, block).sum((1, 3))
            d = d + 0.01 * (abs(dx) + abs(dy))
            better = d < best
            best[better] = d[better]
            sh[better] = (dx, dy)
    gx, gy = gradients(a.mean(-1), 0.7)

    def bs(v):
        return v[:hb * block, :wb * block].reshape(hb, block, wb, block).sum((1, 3))
    sxx, syy, sxy = bs(gx * gx), bs(gy * gy), bs(gx * gy)
    tr, det = sxx + syy, sxx * syy - sxy * sxy
    lam = (tr - np.sqrt(np.maximum(tr * tr - 4 * det, 0))) / 2
    pinned = (sxx > 40) if only_x else (lam > 15)
    m = search // block + 1
    pinned[:m] = pinned[-m:] = False
    pinned[:, :m] = pinned[:, -m:] = False
    return sh, pinned


def arrows(rgb, sh, pinned, name, color=(255, 230, 0), block=8, k=3):
    im = save(dim(rgb), name, k)
    d = ImageDraw.Draw(im)
    for by, bx in zip(*np.nonzero(pinned)):
        x, y = (bx * block + block / 2) * k, (by * block + block / 2) * k
        dx, dy = sh[by, bx] * k
        if dx == 0 and dy == 0:
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(160, 160, 160))
            continue
        d.line([x, y, x + dx, y + dy], fill=color, width=3)
        d.ellipse([x + dx - 4, y + dy - 4, x + dx + 4, y + dy + 4], fill=color)
    im.save(os.path.join(OUT, name))


def shared_shift(sh, pinned):
    v, n = np.unique(sh[pinned], axis=0, return_counts=True)
    return v[n.argmax()]


# ================= real picture =================
real = Image.open(os.path.join(HERE, "input-living-room.png")).convert("RGB")
real = np.asarray(real.resize((640, int(real.height * 640 / real.width)), Image.LANCZOS), float)
save(real, "real.png")
L, RG, BY = opponent(real)
save(np.stack([L] * 3, -1), "real-light-dark.png")
save(signed(RG, (255, 40, 40), (40, 220, 40)), "real-red-green.png")
save(signed(BY, (60, 90, 255), (240, 220, 30)), "real-blue-yellow.png")

dog = ndi.gaussian_filter(L, 1) - ndi.gaussian_filter(L, 3)
save(signed(dog, (255, 255, 255), (0, 0, 0)), "real-contrast.png")
for nm, s in (("fine", 1), ("medium", 4), ("coarse", 12)):
    band = ndi.gaussian_filter(L, s) - ndi.gaussian_filter(L, s * 1.6)
    save(signed(band, (255, 255, 255), (0, 0, 0)), "real-scale-%s.png" % nm)

gx, gy = gradients(L, 1.5)
mag = np.hypot(gx, gy)
tilt = (np.degrees(np.arctan2(gy, gx)) + 90) % 180          # tilt of the edge itself
save(hsv(tilt / 180, np.ones_like(mag), np.clip(mag / np.percentile(mag, 99), 0, 1)), "real-tilt.png")

leg = Image.new("RGB", (360, 70), (20, 20, 20))             # tilt color key
d = ImageDraw.Draw(leg)
for i, t in enumerate((0, 30, 60, 90, 120, 150)):
    c = tuple(int(v) for v in hsv(np.array(t / 180), np.array(1.0), np.array(1.0)))
    cx, a = 30 + i * 60, np.radians(t)
    d.line([cx - 20 * np.cos(a), 30 - 20 * np.sin(a), cx + 20 * np.cos(a), 30 + 20 * np.sin(a)], fill=c, width=4)
    d.text((cx - 8, 56), str(t), fill=(220, 220, 220))
leg.save(os.path.join(OUT, "tilt-key.png"))

# lines: thin the edges, then keep long runs of edge pixels that share a tilt
def find_lines(lum, min_len=30):
    """Returns the lines as (tilt in degrees, pixel mask).  Tilt is banded
    in steps of 22.5 degrees, with bands centered on 0, 22.5, 45, ..."""
    gx, gy = gradients(lum, 1.5)
    mag = np.hypot(gx, gy)
    tilt = (np.degrees(np.arctan2(gy, gx)) + 90) % 180
    band = np.round(tilt / 22.5).astype(int) % 8
    q = (np.round(np.degrees(np.arctan2(gy, gx)) / 45) % 4).astype(int)
    thin = np.zeros_like(mag, bool)
    for k, (dy, dx) in enumerate(((0, 1), (1, 1), (1, 0), (1, -1))):
        nb = np.maximum(np.roll(mag, (dy, dx), (0, 1)), np.roll(mag, (-dy, -dx), (0, 1)))
        thin |= (q == k) & (mag >= nb)
    thin &= mag > max(np.percentile(mag, 88), 1.0)
    found = []
    for b in range(8):
        lab, n = ndi.label(thin & (band == b), np.ones((3, 3)))
        for i, sl in enumerate(ndi.find_objects(lab)):
            if max(sl[0].stop - sl[0].start, sl[1].stop - sl[1].start) >= min_len:
                found.append((b * 22.5, lab == i + 1))
    return found

real_lines = find_lines(L)
lines = dim(real, 0.25)
for t, m in real_lines:
    lines[m] = hsv(np.array(t / 180), np.array(1.0), np.array(1.0))
n_lines = len(real_lines)
save(lines, "real-lines.png")

def harris(lum, sigma=1.5):
    hx, hy = gradients(lum, 1.0)
    a, b, c = (ndi.gaussian_filter(v, sigma) for v in (hx * hx, hy * hy, hx * hy))
    return a * b - c * c - 0.05 * (a + b) ** 2

def corners(rgb, name, k=1, top=99.3):
    r = harris(opponent(rgb)[0])
    pk = (r == ndi.maximum_filter(r, 9)) & (r > np.percentile(r, top))
    im = save(dim(rgb, 0.5), name, k)
    d = ImageDraw.Draw(im)
    for y, x in zip(*np.nonzero(pk)):
        d.ellipse([x * k - 5, y * k - 5, x * k + 5, y * k + 5], outline=(255, 230, 0), width=2)
    im.save(os.path.join(OUT, name))
    return [(int(x), int(y)) for y, x in zip(*np.nonzero(pk))]

n_corners_real = len(corners(real, "real-corners.png"))
tex = np.sqrt(np.maximum(ndi.uniform_filter(L * L, 9) - ndi.uniform_filter(L, 9) ** 2, 0))
save(np.stack([norm(np.minimum(tex, np.percentile(tex, 99)))] * 3, -1), "real-texture.png")

lab = flood([L, RG, BY], [6, 6, 6])
mean, rand, n_real_fields, cnt = paint_fields(lab, real, 40)
save(mean, "real-flood-mean.png")
save(rand, "real-flood-fields.png")
print("real: lines", n_lines, "corners", n_corners_real, "fields>=40px", n_real_fields,
      "all fields", lab.max() + 1, "largest field share %.2f" % (cnt.max() / lab.size),
      "share of pixels in fields under 40 px %.2f" % (cnt[cnt < 40].sum() / lab.size))

# ================= drawn scene =================
A, RA, INK = scene()
save(A, "scene.png", 3)
save(np.stack([norm(-RA)] * 3, -1), "scene-range.png", 3)            # near = bright
LA, RGA, BYA = opponent(A)

lab_c = flood([LA, RGA, BYA], [6, 6, 6])
_, rand_c, n_c, _ = paint_fields(lab_c, A, 20)
save(rand_c, "scene-flood-color.png", 3)
lab_r = flood([LA, RGA, BYA, RA], [6, 6, 6, 0.08], relative=(3,))
mean_r, rand_r, n_r, cnt_r = paint_fields(lab_r, A, 20)
save(rand_r, "scene-flood-color-range.png", 3)
print("scene fields: color only", n_c, " color+Range", n_r)

# size: pixel count against physical extent
def field_at(lab, x, y):
    return lab[y, x]
for name, (rgb_, rng_) in (("ball at 1.2 m", (A, RA)), ("ball at 0.9 m", scene(ball_r=0.9)[:2])):
    l_ = flood(list(opponent(rgb_)) + [rng_], [6, 6, 6, 0.08], relative=(3,))
    f = l_[120, 230]
    px = int((l_ == f).sum())
    r = float(rng_[l_ == f].mean())
    print("size:", name, "pixels", px, "Range %.2f" % r, "area m2 %.3f" % (px * (r * RAD_PER_PX) ** 2))
f = lab_r[floor_row(2.0) - 5, 95]
print("size: red box lower part pixels", int((lab_r == f).sum()))

scene_corners = corners(A, "scene-corners.png", 3, top=98.7)
n_corners_scene = len(scene_corners)

# curvature: how fast the edge's direction turns along the edge
cx_, cy_ = gradients(LA, 2.5)
cm = np.hypot(cx_, cy_) + 1e-9
kappa = np.abs(np.gradient(cx_ / cm, axis=1) + np.gradient(cy_ / cm, axis=0))
edge = cm > np.percentile(cm, 90)
cur = dim(A, 0.3)
cur[edge] = (np.clip(kappa / 0.06, 0, 1)[..., None] * np.array((255, 230, 0)) + 40)[edge]
save(cur, "scene-curvature.png", 3)

# movement of a thing, body still
B, RB, _ = scene(box_dx=6)
save(B, "scene-box-moved.png", 3)
sh, pin = block_shift(A, B)
shB, pinB = sh, pin
arrows(A, sh, pin, "scene-motion.png")
print("box moved: shifts found", np.unique(sh[pin], axis=0, return_counts=True))
onset = np.abs(B - A).sum(-1)
save(np.stack([norm(onset)] * 3, -1), "scene-change.png", 3)

# body turns and the box moves: subtract the shift most patches share
C, RC, _ = scene(box_dx=6, cam_dx=-8)
save(C, "scene-turned.png", 3)
sh, pin = block_shift(A, C)
arrows(A, sh, pin, "scene-turn-raw.png")
common = shared_shift(sh, pin)
left = sh - common
shC, pinC = sh, pin
arrows(A, left, pin, "scene-turn-leftover.png", color=(255, 60, 220))
print("turn: shared shift", common, " leftover", np.unique(left[pin], axis=0, return_counts=True))

# looming: the ball comes from 1.2 m to 0.9 m
D, RD, _ = scene(ball_r=0.9)
save(D, "scene-ball-near.png", 3)
sh, pin = block_shift(A, D)
arrows(A, sh, pin, "scene-looming.png")
save(signed(RA - RD, (255, 60, 60), (60, 60, 255), lim=1.0), "scene-range-change.png", 3)

# two eyes: second view shifted by 6/Range pixels
E, RE, _ = scene(eye_k=6.0)
save(E, "scene-right-eye.png", 3)
sh, pin = block_shift(A, E, search=12, only_x=True)
shE, pinE = sh, pin
im = save(dim(A, 0.4), "scene-two-eye.png", 3)
d = ImageDraw.Draw(im)
for by, bx in zip(*np.nonzero(pin)):
    v = -sh[by, bx, 0]
    c = (255, max(255 - 24 * v, 0), 0) if v > 0 else (140, 140, 140)
    d.rectangle([bx * 24 + 2, by * 24 + 2, bx * 24 + 21, by * 24 + 21], outline=c, width=2)
    d.text((bx * 24 + 8, by * 24 + 6), str(v), fill=c)
im.save(os.path.join(OUT, "scene-two-eye.png"))

# border ownership: at a Range jump the nearer side owns the edge
own = dim(A, 0.4)
for ax in (0, 1):
    a_sl = [slice(None)] * 2
    b_sl = [slice(None)] * 2
    a_sl[ax], b_sl[ax] = slice(0, -1), slice(1, None)
    a_sl, b_sl = tuple(a_sl), tuple(b_sl)
    ra, rb = RA[a_sl], RA[b_sl]
    jump = np.abs(ra - rb) / np.minimum(ra, rb) > 0.08
    near_a = np.zeros((H, W), bool)
    near_b = np.zeros((H, W), bool)
    near_a[a_sl] = jump & (ra < rb)
    near_b[b_sl] = jump & (rb < ra)
    far = np.zeros((H, W), bool)
    far[b_sl] |= jump & (ra < rb)
    far[a_sl] |= jump & (rb < ra)
    own[far] = (40, 90, 255)
    own[near_a | near_b] = (255, 230, 0)
save(own, "scene-border-owner.png", 3)

# closure: an outline is closed if filling it gains area
filled = ndi.binary_fill_holes(INK) & ~INK
clo = dim(A, 0.4)
clo[INK] = (255, 255, 255)
clo[filled] = (60, 220, 90)
save(clo, "scene-closure.png", 3)
print("closure: enclosed pixels", int(filled.sum()), "corners in scene", n_corners_scene)

# gradient: the steady change of Light across a field (direction and rate)
im = save(dim(A, 0.6), "scene-gradient.png", 3)
d = ImageDraw.Draw(im)
yy_, xx_ = np.mgrid[0:H, 0:W]
for f in np.nonzero(cnt_r >= 600)[0]:
    m = lab_r == f
    X = np.stack([xx_[m], yy_[m], np.ones(m.sum())], 1)
    (a, b, _), *_ = np.linalg.lstsq(X, LA[m], rcond=None)
    rate = float(np.hypot(a, b))
    x, y = xx_[m].mean() * 3, yy_[m].mean() * 3
    if rate < 0.1:
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(160, 160, 160))
        continue
    ex, ey = x + 60 * a / rate, y + 60 * b / rate
    d.line([x, y, ex, ey], fill=(255, 230, 0), width=4)
    d.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=(255, 230, 0))
    print("gradient: field at (%d,%d) pixels %d rate %.2f per pixel, direction %.0f degrees"
          % (x / 3, y / 3, m.sum(), rate, np.degrees(np.arctan2(b, a))))
im.save(os.path.join(OUT, "scene-gradient.png"))

# ================= JSON examples: what each extractor would emit =================
# Shapes follow the experiment platform: a candidate is its FeatureGroupObs, a
# relationship is its RelationObs, a movement is the paper's Transform of Deltas.
# Tick, track and concept numbers are illustrative; every other number is
# computed from the drawn scene (or, where said, the room picture).
import json
TICK = 12
DEG_PER_PX = 71.0 / W
TRACKS = {"self": 0, "wall": 1, "floor": 2, "box_top": 3, "stripe": 4, "box_bottom": 5,
          "gray_box": 6, "ball": 7, "frame_inside": 8}
SEED = {"wall": (5, 5), "floor": (5, 190), "box_top": (95, 65), "stripe": (95, 88),
        "box_bottom": (95, 110), "gray_box": (170, 90), "ball": (230, 116), "frame_inside": (275, 40)}
MASK = {k: lab_r == lab_r[y, x] for k, (x, y) in SEED.items()}
TEX_S = np.sqrt(np.maximum(ndi.uniform_filter(LA * LA, 9) - ndi.uniform_filter(LA, 9) ** 2, 0))


def r1(v):
    return round(float(v), 1)


def cand(name, kind="flood", extra=None, lane="view", **attrs):
    m = MASK[name]
    ys, xs = np.nonzero(m)
    ch = {"light": r1(LA[m].mean()), "red_green": r1(RGA[m].mean()),
          "blue_yellow": r1(BYA[m].mean()), "range": round(float(RA[m].mean()), 2)}
    ch.update(extra or {})
    d = {"tick": TICK, "lane": lane, "feature_kind": kind,
         "locus": [int(round(xs.mean())), int(round(ys.mean()))],
         "channels": ch, "cell_count": int(m.sum()), "salience": 0.0, "onset": False, "offset": False}
    d.update(attrs)
    return d


def rel(channel, a, b, value):
    return {"channel": channel, "first_track": TRACKS[a], "second_track": TRACKS[b],
            "first_concept": "C%d" % TRACKS[a], "second_concept": "C%d" % TRACKS[b], "value": value}


def self_rels(name, rng=RA):
    m = MASK[name]
    ys, xs = np.nonzero(m)
    return [rel("distance", "self", name, round(float(rng[m].mean()), 2)),
            rel("direction", "self", name, r1((xs.mean() - W / 2) * DEG_PER_PX)),
            rel("elevation", "self", name, r1((H / 2 - ys.mean()) * DEG_PER_PX))]


def field_shift(m, sh, pin, block=8):
    near = ndi.binary_dilation(m, iterations=5)
    by, bx = np.nonzero(pin)
    keep = near[np.minimum(by * block + block // 2, H - 1), np.minimum(bx * block + block // 2, W - 1)]
    v, n = np.unique(sh[by[keep], bx[keep]], axis=0, return_counts=True)
    return [int(c) for c in v[n.argmax()]], int(keep.sum())


def neighbors(m):
    ring = ndi.binary_dilation(m, iterations=2) & ~m
    ids, n = np.unique(lab_r[ring], return_counts=True)
    return ids[n >= 5]


EX = {}
EX["shapes"] = {"tracks": TRACKS,
                "self": {"tick": TICK, "lane": "body", "feature_kind": "self", "locus": None,
                         "channels": {}, "cell_count": 1},
                "relationships_self_to_box_top": self_rels("box_top"),
                "relationship_box_top_to_stripe": rel("edge_distance", "box_top", "stripe", 0.0)}
EX["f1"] = cand("box_top")
EX["f2"] = {"channels": {"light": EX["f1"]["channels"]["light"]}}
EX["f3"] = {"channels": {k: EX["f1"]["channels"][k] for k in ("red_green", "blue_yellow")}}

m = MASK["ball"]
ring = ndi.binary_dilation(m, iterations=4) & ~m
EX["f4"] = cand("ball", extra={"contrast": r1(LA[m].mean() - LA[ring].mean())})

EX["f5"] = {"lanes": [{"lane": "view_coarse", "pixels": [W // 4, H // 4], "covers": "whole view"},
                      {"lane": "view_fine", "pixels": [80, 50], "covers": "window", "window_center": EX["f1"]["locus"]}],
            "same_field_in_each": [dict(cand("box_top", lane="view_coarse"), cell_count=int(MASK["box_top"].sum() // 16)),
                                   cand("box_top", lane="view_fine")]}

scene_lines = find_lines(LA)
def line_obs(t, lm):
    ys, xs = np.nonzero(lm)
    return {"tick": TICK, "lane": "view", "feature_kind": "line",
            "locus": [int(round(xs.mean())), int(round(ys.mean()))],
            "channels": {"tilt": t}, "cell_count": int(lm.sum()), "salience": 0.0, "onset": False, "offset": False}
box_edge = min(scene_lines, key=lambda tl: abs(np.nonzero(tl[1])[1].mean() - 95) + abs(np.nonzero(tl[1])[0].mean() - 58))
outline_side = min(scene_lines, key=lambda tl: abs(np.nonzero(tl[1])[1].mean() - 20) + abs(np.nonzero(tl[1])[0].mean() - 40))
EX["f6"] = {"box_top_edge": {"channels": {"tilt": box_edge[0]}}, "outline_left_side": {"channels": {"tilt": outline_side[0]}}}
EX["f7"] = [line_obs(*box_edge), line_obs(*outline_side)]
print("scene lines:", sorted((t, int(lm.sum())) for t, lm in scene_lines))

gxs, gys = gradients(LA, 1.0)
mags = np.hypot(gxs, gys)
bands = np.round(((np.degrees(np.arctan2(gys, gxs)) + 90) % 180) / 22.5).astype(int) % 8
def corner_obs(pt):
    x, y = pt
    sl = (slice(max(y - 7, 0), y + 8), slice(max(x - 7, 0), x + 8))
    w = np.bincount(bands[sl].ravel(), mags[sl].ravel(), 8)
    top = [int(b) for b in np.argsort(w)[::-1] if w[b] > 0.25 * w.max()][:2]
    tilts = sorted(b * 22.5 for b in top)
    return {"tick": TICK, "lane": "view", "feature_kind": "corner", "locus": [x, y],
            "channels": {"tilt_a": tilts[0], "tilt_b": tilts[1] if len(tilts) > 1 else None},
            "cell_count": 1, "salience": 0.0, "onset": False, "offset": False}
EX["f8"] = [corner_obs(min(scene_corners, key=lambda p: abs(p[0] - 60) + abs(p[1] - 58))),
            corner_obs(min(scene_corners, key=lambda p: abs(p[0] - 50) + abs(p[1] - 20)))]

border = m & ~ndi.binary_erosion(m)
EX["f9"] = cand("ball", extra={"outline_curvature": round(float(np.median(kappa[border])), 3)})
EX["f9_compare"] = {"ball_radius_pixels": 22, "one_over_radius": round(1 / 22, 3)}

big = np.argmax(cnt)
fm = lab == big
EX["f10"] = {"room_floor": {"tick": TICK, "lane": "view", "feature_kind": "flood",
                            "channels": {"light": r1(L[fm].mean()), "red_green": r1(RG[fm].mean()),
                                         "blue_yellow": r1(BY[fm].mean()), "texture": r1(tex[fm].mean())},
                            "cell_count": int(fm.sum())},
             "drawn_wall": cand("wall", extra={"texture": r1(TEX_S[ndi.binary_erosion(MASK["wall"], iterations=6)].mean())})}

chg, n = ndi.label(onset > 0)
EX["f11"] = {"tick": TICK + 1, "changed_regions": [
    {"x": [int(sl[1].start), int(sl[1].stop - 1)], "y": [int(sl[0].start), int(sl[0].stop - 1)],
     "pixels": int((chg[sl] == i + 1).sum())} for i, sl in enumerate(ndi.find_objects(chg))]}

shift, n_p = field_shift(MASK["box_top"], shB, pinB)
EX["f12"] = dict(cand("box_top"), motion={"dx": shift[0], "dy": shift[1], "patches": n_p})
lshift, n_p = field_shift(MASK["box_top"], left, pinC)
EX["f13"] = {"tick": TICK + 1, "shared_shift": {"dx": int(common[0]), "dy": int(common[1])},
             "patches_measured": int(pinC.sum()),
             "patches_agreeing": int((shC[pinC] == common).all(1).sum()),
             "box_top_leftover_motion": {"dx": lshift[0], "dy": lshift[1], "patches": n_p}}

EX["f14"] = {"candidate_attribute": {"looming": True, "range_change": round(float(RD[125, 230] - RA[116, 230]), 2)},
             "relationship_to_self": rel("distance_change", "self", "ball", round(float(RD[116, 230] - RA[116, 230]), 2))}

EX["f15"] = {name: {"offset_pixels": int(-field_shift(MASK[name], shE, pinE)[0][0]),
                    "true_range": round(float(RA[MASK[name]].mean()), 2)}
             for name in ("box_top", "gray_box", "ball")}

EX["f16"] = [rel("in_front", a, b, "first" if RA[MASK[a]].mean() < RA[MASK[b]].mean() else "second")
             for a, b in (("box_top", "wall"), ("gray_box", "wall"), ("ball", "wall"))]

def enclosed_by(name):
    ids = neighbors(MASK[name])
    return len(ids) == 1
EX["f17"] = {name: dict(cand(name, extra={"enclosed": enclosed_by(name)}), neighbor_fields=int(len(neighbors(MASK[name]))))
             for name in ("frame_inside", "stripe")}

EX["f18"] = cand("ball", extra={"size_m2": round(float(MASK["ball"].sum() * (1.2 * RAD_PER_PX) ** 2), 3)})

X = np.stack([xx_[m], yy_[m], np.ones(m.sum())], 1)
(ga, gb, _), *_ = np.linalg.lstsq(X, LA[m], rcond=None)
EX["f19"] = cand("ball", extra={"light_gradient_rate": round(float(np.hypot(ga, gb)), 2),
                                "light_gradient_direction": r1(np.degrees(np.arctan2(gb, ga)))})


# ================= JSON examples: what a change looks like (Deltas) =================
# A Delta is a feature type and the change in its value, and nothing else.  A
# Transform is a set of Deltas, at most one per feature type of ONE group, and
# nothing else: which thing, which tick and which situation are edges in the
# graph.  A relationship's values (distance, direction, ...) are features of that
# relationship's own group, so each relationship has its own set of Deltas.
# The "before"/"after" readings printed beside each Transform are illustration.
FLOOR = {"light": 0.5, "red_green": 0.5, "blue_yellow": 0.5, "contrast": 0.5, "range": 0.01,
         "outline_curvature": 0.002, "size_m2": 0.002, "light_gradient_rate": 0.02,
         "light_gradient_direction": 1.0, "texture": 0.2, "offset_pixels": 1,
         "distance": 0.01, "direction": 0.1, "elevation": 0.1}
ROUND = {"range": 2, "outline_curvature": 3, "size_m2": 3, "light_gradient_rate": 2, "distance": 2, "direction": 2}


def rnd(k, v):
    return round(float(v), ROUND.get(k, 1))


def measure(rgb, rng, seed):
    """Every feature of the field under `seed`, and of its relationship to self."""
    l, rg, by = opponent(rgb)
    lb = flood([l, rg, by, rng], [6, 6, 6, 0.08], relative=(3,))
    m = lb == lb[seed[1], seed[0]]
    ys, xs = np.nonzero(m)
    ring = ndi.binary_dilation(m, iterations=4) & ~m
    gx_, gy_ = gradients(l, 2.5)
    cm_ = np.hypot(gx_, gy_) + 1e-9
    kap = np.abs(np.gradient(gx_ / cm_, axis=1) + np.gradient(gy_ / cm_, axis=0))
    border = m & ~ndi.binary_erosion(m)
    (a, b, _), *_ = np.linalg.lstsq(np.stack([xs, ys, np.ones(len(xs))], 1), l[m], rcond=None)
    r = float(rng[m].mean())
    ch = {"light": l[m].mean(), "red_green": rg[m].mean(), "blue_yellow": by[m].mean(), "range": r,
          "contrast": l[m].mean() - l[ring].mean(), "outline_curvature": np.median(kap[border]),
          "size_m2": m.sum() * (r * RAD_PER_PX) ** 2, "light_gradient_rate": np.hypot(a, b),
          "light_gradient_direction": np.degrees(np.arctan2(b, a))}
    rl = {"distance": r, "direction": (xs.mean() - W / 2) * DEG_PER_PX, "elevation": (H / 2 - ys.mean()) * DEG_PER_PX}
    return ({k: rnd(k, v) for k, v in ch.items()}, {k: rnd(k, v) for k, v in rl.items()}, m, lb)


def between(ra, rb):
    """Relationship between two things, from each one's relationship to self."""
    def vec(q):
        d, e = np.radians(q["direction"]), np.radians(q["elevation"])
        return q["distance"] * np.array([np.cos(e) * np.sin(d), np.sin(e), np.cos(e) * np.cos(d)])
    return {"distance": rnd("distance", np.linalg.norm(vec(ra) - vec(rb)))}


def deltas(before, after, keys):
    out = []
    for k in keys:
        d = after[k] - before[k]
        if abs(d) >= FLOOR[k]:
            out.append({"type": k.upper(), "value": rnd(k, d)})
    return out


def group(before, after, keys):
    """One group's before and after readings (illustration) and its Transform."""
    return {"before": {k: before[k] for k in keys}, "after": {k: after[k] for k in keys},
            "transform": {"deltas": deltas(before, after, keys)}}


CORE = ("light", "red_green", "blue_yellow", "range")
RELS = ("distance", "direction", "elevation")
DX = {}

# --- event: the ball rolls toward the robot, 1.2 m to 0.9 m ---
c0, r0, m0, _ = measure(A, RA, (230, 116))
c1, r1_, m1, _ = measure(D, RD, (230, 125))
_, box_rel, _, _ = measure(A, RA, SEED["box_top"])
DX["full"] = {"ball_feature_group": group(c0, c1, list(c0)),
              "ball_and_self_relationship_group": group(r0, r1_, RELS),
              "ball_and_box_top_relationship_group": group(between(r0, box_rel), between(r1_, box_rel), ["distance"])}
DX["d1"] = {"ball_feature_group": group(c0, c1, CORE)}
DX["d9"] = group(c0, c1, ["outline_curvature"])
DX["d14"] = {"ball_feature_group": group(c0, c1, ["range"]),
             "ball_and_self_relationship_group": group(r0, r1_, ["distance"])}
DX["d18"] = dict(group(c0, c1, ["size_m2"]), cell_count_before=int(m0.sum()), cell_count_after=int(m1.sum()))
DX["d19"] = group(c0, c1, ["light_gradient_rate", "light_gradient_direction"])
E2 = scene(ball_r=0.9, eye_k=6.0)[0]
shE2, pinE2 = block_shift(D, E2, search=12, only_x=True)
DX["d15"] = group({"offset_pixels": int(-field_shift(m0, shE, pinE)[0][0])},
                  {"offset_pixels": int(-field_shift(m1, shE2, pinE2)[0][0])}, ["offset_pixels"])

# --- event: a shadow falls on the red box (its light drops to 70 percent) ---
F = A.copy()
F[floor_row(2.0) - 60:floor_row(2.0), 60:130] *= 0.7
s0, _, _, _ = measure(A, RA, SEED["box_top"])
s1, _, _, _ = measure(F, RA, SEED["box_top"])
save(F, "scene-shadow.png", 3)
DX["d2"] = group(s0, s1, ["light"])
DX["d3"] = dict(group(s0, s1, ["red_green", "blue_yellow"]),
                divided_by_light={"before": {"red_green": round(s0["red_green"] / s0["light"], 2),
                                             "blue_yellow": round(s0["blue_yellow"] / s0["light"], 2)},
                                  "after": {"red_green": round(s1["red_green"] / s1["light"], 2),
                                            "blue_yellow": round(s1["blue_yellow"] / s1["light"], 2)}})
DX["d4"] = group(s0, s1, ["contrast"])

# --- event: the robot's body rolls, so the picture turns 22.5 degrees ---
ROLL = 22.5
Rimg = np.asarray(Image.fromarray(A.astype(np.uint8)).rotate(ROLL, Image.NEAREST, fillcolor=(150, 170, 190)), float)
save(Rimg, "scene-rolled.png", 3)
LR = opponent(Rimg)[0]


def rolled(x, y):
    a = np.radians(ROLL)
    dx, dy = x - W / 2, y - H / 2
    return W / 2 + dx * np.cos(a) + dy * np.sin(a), H / 2 - dx * np.sin(a) + dy * np.cos(a)


def short_way(d):
    return (d + 90) % 180 - 90


def nearest_line(found, x, y):
    return min(found, key=lambda tl: abs(np.nonzero(tl[1])[1].mean() - x) + abs(np.nonzero(tl[1])[0].mean() - y))


def corner_tilts(lum, pt):
    hx, hy = gradients(lum, 1.0)
    mg = np.hypot(hx, hy)
    bd = np.round(((np.degrees(np.arctan2(hy, hx)) + 90) % 180) / 22.5).astype(int) % 8
    x, y = pt
    sl = (slice(max(y - 7, 0), y + 8), slice(max(x - 7, 0), x + 8))
    w = np.bincount(bd[sl].ravel(), mg[sl].ravel(), 8)
    return sorted(b * 22.5 for b in np.argsort(w)[::-1][:2])


lb, la = nearest_line(scene_lines, 95, 58), nearest_line(find_lines(LR), *rolled(95, 58))
DX["d6"] = {"before": {"tilt": lb[0]}, "after": {"tilt": la[0]},
            "transform": {"deltas": [{"type": "TILT", "value": short_way(la[0] - lb[0])}]}}
DX["d7"] = DX["d6"]
cb = min(scene_corners, key=lambda p: abs(p[0] - 60) + abs(p[1] - 58))
rc = rolled(60, 58)
ca = min(corners(Rimg, "scene-rolled-corners.png", 3, top=98.7), key=lambda p: abs(p[0] - rc[0]) + abs(p[1] - rc[1]))
tb, ta = corner_tilts(LA, cb), corner_tilts(LR, ca)
if abs(short_way(ta[0] - tb[0])) + abs(short_way(ta[1] - tb[1])) > abs(short_way(ta[1] - tb[0])) + abs(short_way(ta[0] - tb[1])):
    ta = ta[::-1]                      # pair each tilt with the one it turned into
DX["d8"] = {"before": {"tilt_a": tb[0], "tilt_b": tb[1]}, "after": {"tilt_a": ta[0], "tilt_b": ta[1]},
            "transform": {"deltas": [{"type": "TILT_A", "value": short_way(ta[0] - tb[0])},
                                     {"type": "TILT_B", "value": short_way(ta[1] - tb[1])}]}}

# --- event: the room's lights dim to 70 percent (the room picture) ---
dimmed = real * 0.7
Ld = opponent(dimmed)[0]
texd = np.sqrt(np.maximum(ndi.uniform_filter(Ld * Ld, 9) - ndi.uniform_filter(Ld, 9) ** 2, 0))
DX["d10"] = group({"light": r1(L[fm].mean()), "texture": r1(tex[fm].mean())},
                  {"light": r1(Ld[fm].mean()), "texture": r1(texd[fm].mean())}, ["light", "texture"])

# --- event: the red box slides 6 pixels right, body still ---
bc0, b0, _, _ = measure(A, RA, SEED["box_top"])
bc1, b1, _, _ = measure(B, RB, (SEED["box_top"][0] + 6, SEED["box_top"][1]))
DX["d12"] = {"box_top_feature_group": group(bc0, bc1, CORE),
             "box_top_and_self_relationship_group": group(b0, b1, RELS)}

# --- event: the robot turns (view shifts 8 pixels left) while the box slides 6 right ---
DX["d13"] = {}
for name, dx in (("frame_inside", -8), ("ball", -8), ("box_top", -2)):
    _, q0, _, _ = measure(A, RA, SEED[name])
    _, q1, _, _ = measure(C, RC, (SEED[name][0] + dx, SEED[name][1]))
    DX["d13"]["%s_and_self_relationship_group" % name] = group(q0, q1, ["direction"])

# --- event: the ball rolls away, from 1.2 m to 3.5 m, ending behind the red box ---
G, RG_, _ = scene(ball_r=3.5)
_, _, mg_, _ = measure(G, RG_, (230, 98))
def order(ra, rb):
    return "nearer" if ra < rb else "farther"      # the pair's first member, seen from self
o0 = order(RA[MASK["ball"]].mean(), RA[MASK["box_top"]].mean())
o1 = order(RG_[mg_].mean(), RG_[MASK["box_top"]].mean())
DX["d16"] = {"ball_and_box_top_relationship_group": {
    "before": {"depth_order": o0}, "after": {"depth_order": o1},
    "transform": {"deltas": [{"type": "DEPTH_ORDER", "from": o0, "to": o1}]}}}

# --- event: the closed outline on the wall opens ---
Hh, RH, _ = scene(gap=True)
_, _, mi, lbh = measure(Hh, RH, SEED["frame_inside"])
DX["d17"] = {"before": {"enclosed": True, "cell_count": int(MASK["frame_inside"].sum())},
             "after": {"field_still_exists": bool(lbh[SEED["frame_inside"][1], SEED["frame_inside"][0]] != lbh[5, 5]),
                       "pixels_joined_the_wall_field": True},
             "transform": None}
save(Hh, "scene-outline-open.png", 3)

EX["deltas"] = DX
json.dump(EX, open(os.path.join(HERE, "examples.json"), "w"), indent=2)
print("wrote examples.json")
