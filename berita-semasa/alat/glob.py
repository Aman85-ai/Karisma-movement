#!/usr/bin/env python3
"""Glob malam 3D -> MP4, dengan negara timbul yang menyala.

  python3 alat/glob.py babak/01-pembukaan-januari/glob.json keluar.mp4 [--frame 2.5 imej.png]

JSON: durasi, kamera[{t,lon,lat,r,cy}], negara[{id,warna,kunci:[[t,terang]...]}] , pin{nama:[lon,lat]}
Kedudukan pin setiap bingkai ditulis ke <keluar>-pin.json untuk label dalam index.html.
"""
import json, sys, os, subprocess
import numpy as np, cv2
from multiprocessing import Pool
cv2.setNumThreads(1)
W, H, FPS = 1080, 1920, 30
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
D = os.path.join(ROOT, 'data')

def topo(path, obj):
    t = json.load(open(path)); s, o = t['transform']['scale'], t['transform']['translate']
    arcs = [np.cumsum(np.array(a, float), 0) * s + o for a in t['arcs']]
    def ring(r):
        out = []
        for i in r:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.append(a if not out else a[1:])
        return np.vstack(out)
    res = {}
    for g in t['objects'][obj]['geometries']:
        if not g.get('arcs'): continue
        polys = [g['arcs']] if g['type'] == 'Polygon' else g['arcs']
        res.setdefault(str(g.get('id', g.get('properties', {}).get('name', 'land'))), []).extend([[ring(r) for r in p] for p in polys])
    return res, arcs

def xyz(ll):
    lo, la = np.radians(ll[:, 0]), np.radians(ll[:, 1])
    return np.stack([np.cos(la) * np.sin(lo), np.sin(la), np.cos(la) * np.cos(lo)], 1)

def rot(lon, lat):
    a, b = np.radians(lon), np.radians(lat)
    return np.array([[np.cos(a), 0, -np.sin(a)],
                     [-np.sin(b) * np.sin(a), np.cos(b), -np.sin(b) * np.cos(a)],
                     [np.cos(b) * np.sin(a), np.sin(b), np.cos(b) * np.cos(a)]])

def smooth(x): x = np.clip(x, 0, 1); return x * x * x * (x * (6 * x - 15) + 10)
def kunci(ks, t, ease=True):
    if t <= ks[0][0]: return ks[0][1]
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if t <= b:
            u = (t - a) / (b - a); return x + (y - x) * (smooth(u) if ease else u)
    return ks[-1][1]

G = {}
def init(cfg):
    G['cfg'] = cfg
    rel = cv2.imread(f'{D}/SR_HR.tif', cv2.IMREAD_GRAYSCALE)
    G['rel'] = rel; h, w = rel.shape
    land, _ = topo(f'{D}/land-10m.json', 'land')
    m = np.zeros((h // 2, w // 2), np.uint8)
    for ps in land.values():
        for p in ps:
            rr = []
            for r in p:   # sambung semula garisan yang melintasi longitud 180 dan kutub
                lo = np.unwrap(r[:, 0], period=360); la = r[:, 1]
                if abs(lo[-1] - lo[0]) > 180: lo = np.r_[lo, lo[-1], lo[0]]; la = np.r_[la, -90, -90]
                rr.append(np.stack([lo, la], 1))
            for o in (-360, 0, 360):
                pts = [np.int32(np.round(np.stack([(r[:, 0] + o + 180) / 360 * w / 2, (90 - r[:, 1]) / 180 * h / 2], 1) * 16)) for r in rr]
                t = np.zeros_like(m) if len(pts) > 1 else m
                cv2.fillPoly(t, pts, 255, cv2.LINE_AA, 4)
                if t is not m: np.maximum(m, t, out=m)
    G['land'] = m
    G['night'] = cv2.imread(f'{D}/earth-night.jpg')
    if 'bulan' in cfg: G['bulan'] = cv2.imread(f'{D}/bulan-lroc-4k.jpg')
    c, arcs = topo(f'{D}/countries-10m.json', 'countries')
    # Natural Earth meletakkan Crimea dalam Rusia; ikut sempadan yang diiktiraf PBB (Ukraine)
    krim = [q for q in c['643'] if 32 < q[0][:, 0].mean() < 37 and 44 < q[0][:, 1].mean() < 46.5]
    c['804'] = c['804'] + krim; c['643'] = [q for q in c['643'] if not any(q is k for k in krim)]
    G['neg'] = {n['id']: [[xyz(r) for r in p] for p in c[n['id']]] for n in cfg['negara']}
    c5, arcs5 = topo(f'{D}/countries-50m.json', 'countries')
    G['arcs'] = [xyz(a) for a in arcs if len(a) > 1]
    if 'asap' in cfg:   # tekstur asap berulang: beberapa lapis hingar kabur, 12 darjah setiap ulangan
        q = np.random.default_rng(904); a = np.zeros((768, 768), np.float32)
        for o, k in ((6, 1), (12, .55), (24, .3), (48, .17), (96, .08)):
            n = np.tile(q.random((o, o)).astype(np.float32), (3, 3))
            a += k * cv2.resize(n, (2304, 2304), interpolation=cv2.INTER_CUBIC)[768:1536, 768:1536]
        G['awan'] = (a - a.min()) / (a.max() - a.min())
    rng = np.random.default_rng(2026)
    G['stars'] = np.stack([rng.uniform(0, W, 420), rng.uniform(0, H, 420), rng.uniform(.15, .9, 420) ** 2, rng.choice([1, 1, 1, 2], 420)], 1)

def kamera(t):
    k = G['cfg']['kamera']
    f = lambda n: kunci([[c['t'], c[n]] for c in k if n in c], t)  # setiap medan boleh ada kunci masa sendiri
    R = float(np.exp(kunci([[c['t'], np.log(c['r'])] for c in k if 'r' in c], t)))
    # fx, fy: titik fokus dalam unit jejari Bumi (0,0 = pusat Bumi), untuk babak yang keluar dari Bumi
    fx, fy = (f('fx'), f('fy')) if any('fx' in c for c in k) else (0, 0)
    return f('lon'), f('lat'), R, f('cy') - fy * R, W / 2 - fx * R

def lapisan(out, t, proj, R):
    """Animasi atas glob: garis (lengkung serangan), letupan (gelang), palang (garisan sekatan)."""
    C = G['cfg']; bgr = lambda h: np.array([int(h.lstrip('#')[i:i + 2], 16) for i in (4, 2, 0)], np.float32) / 255
    def tambah(m, c, lebar, kuat=1.0):
        nonlocal out
        m = m.astype(np.float32) / 255
        g = cv2.resize(cv2.GaussianBlur(cv2.resize(m, (W // 2, H // 2)), (0, 0), lebar), (W, H))
        out = out * (1 - m[..., None] * kuat) + m[..., None] * kuat * (c * .6 + .4) + g[..., None] * c * kuat * 1.1
    def garis(a, b, u0, u1, angkat):
        a, b = xyz(np.array([a], float))[0], xyz(np.array([b], float))[0]; w = np.arccos(np.clip(a @ b, -1, 1))
        u = np.linspace(u0, u1, 90)[:, None]
        v = (np.sin((1 - u) * w) * a + np.sin(u * w) * b) / np.sin(w) * (1 + angkat * np.sin(np.pi * u))
        q, p = proj(v); return p[(q[:, 2] > 0) | (np.hypot(q[:, 0], q[:, 1]) > 1)]
    for g in C.get('garis', []):
        u = float(smooth((t - g['mula']) / (g['tiba'] - g['mula']))); ekor = float(np.clip((t - g['tiba']) / .45, 0, 1))
        if u <= 0 or ekor >= 1: continue
        p = garis(g['dari'], g['ke'], ekor, max(u, ekor + .01), g.get('angkat', .22)); m = np.zeros((H, W), np.uint8)
        if len(p) > 1:
            cv2.polylines(m, [np.int32(p * 16)], False, 255, 7, cv2.LINE_AA, 4)
            if u < 1: cv2.circle(m, tuple(int(x * 16) for x in p[-1]), 12 * 16, 255, -1, cv2.LINE_AA, 4)
            tambah(m, bgr(g['warna']), 7)
    for l in C.get('letupan', []):
        u = (t - l['t']) / l.get('tempoh', .7)
        if not 0 < u < 1: continue
        q, p = proj(xyz(np.array([l['di']], float)))
        if q[0, 2] < 0: continue
        m = np.zeros((H, W), np.uint8); c = tuple(int(x * 16) for x in p[0]); e = 1 - (1 - u) ** 3
        cv2.circle(m, c, int((12 + 95 * e) * 16), 255, max(1, int(13 * (1 - u))), cv2.LINE_AA, 4)
        cv2.circle(m, c, int(44 * (1 - u) * 16), 255, -1, cv2.LINE_AA, 4)
        tambah(m, bgr(l.get('warna', '#FFB020')), 13, 1 - u ** 2)
    for b in C.get('palang', []):
        u = float(np.clip((t - b['t']) / .25, 0, 1))
        if u <= 0: continue
        m = np.zeros((H, W), np.uint8); cv2.polylines(m, [np.int32(garis(b['dari'], b['ke'], 0, max(u, .01), 0) * 16)], False, 255, 16, cv2.LINE_AA, 4)
        tambah(m, bgr(b.get('warna', '#FF2D20')), 9)
    return out

def api(out, t, proj):
    """Titik api berkelip: {mula, di: [[lon, lat], ...]}."""
    A = G['cfg']['api']; k = float(np.clip((t - A['mula']) / .5, 0, 1))
    if k <= 0: return out
    m = np.zeros((H, W), np.uint8)
    for i, (q, p) in enumerate(zip(*proj(xyz(np.array(A['di'], float))))):
        if q[2] > 0: cv2.circle(m, tuple(int(v * 16) for v in p), int((6 + 2.5 * np.sin(t * 9 + i * 2.1)) * 16 * k), 255, -1, cv2.LINE_AA, 4)
    m = m.astype(np.float32) / 255; g = cv2.GaussianBlur(m, (0, 0), 16)
    return out * (1 - m[..., None]) + m[..., None] * np.array([.45, .8, 1], np.float32) + g[..., None] * np.array([.05, .35, 1], np.float32) * 3

def asap(out, t, lo, la, ins):
    """Asap hanyut: {kunci: [[t, pekat]], laju: [darjah/s timur, utara], di: [[lon, lat, jejari darjah], ...]}."""
    A = G['cfg']['asap']; k = kunci(A['kunci'], t)
    if k < .01: return out
    w = sum(np.exp(-((lo - x) ** 2 + (la - y) ** 2) / (r * r)) for x, y, r in A['di']); vx, vy = A['laju']
    f = lambda sk, lj: cv2.remap(G['awan'], (((lo - vx * t * lj) * sk) % 12 * 64).astype(np.float32), (((-la + vy * t * lj) * sk) % 12 * 64).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    a = np.clip(np.clip(w, 0, 1) * (f(1, 1) * .65 + f(2.3, 1.4) * .5 - .28) * 1.75, 0, .86) * k
    a = a.astype(np.float32)[..., None] * ins
    return out * (1 - a) + a * np.array([.66, .70, .74], np.float32) * (.72 + .28 * f(1, 1)[..., None])

def laluan(B, n=500):
    """Laluan lapan (free return) dalam unit jejari Bumi: keluar dari Bumi, pusing belakang Bulan, balik."""
    d = np.array(B['di'], float); L = np.hypot(*d); e = d / L; s = np.array([-e[1], e[0]]); m = B['r'] * 1.55
    k = np.array([[-.2, 1.25], [.5, 1.3], [L * .5, .28], [L - m * .6, -m * .95], [L + m * .45, -m * .95], [L + m * 1.02, 0],
                  [L + m * .45, m * .95], [L - m * .6, m * .95], [L * .5, -.28], [.5, -1.3], [-.2, -1.25]])
    P = np.vstack([2 * k[0] - k[1], k, 2 * k[-1] - k[-2]]); out = []
    for i in range(1, len(P) - 2):
        u = np.linspace(0, 1, 60, endpoint=False)[:, None]; a, b, c, f = P[i - 1:i + 3]
        out.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - f) * u ** 2 + (3 * b - a - 3 * c + f) * u ** 3))
    q = np.vstack(out); j = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; w = np.linspace(0, j[-1], n)
    q = np.stack([np.interp(w, j, q[:, i]) for i in (0, 1)], 1)
    return q[:, :1] * e + q[:, 1:] * s

def bulan(out, t, cx, cy, R):
    B = G['cfg']['bulan']; bx, by, r = cx + B['di'][0] * R, cy + B['di'][1] * R, B['r'] * R
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); X, Y = (xx - bx) / r, (by - yy) / r; r2 = X * X + Y * Y
    if r2.min() < 1.2:
        Z = np.sqrt(np.clip(1 - r2, 0, 1)); P = np.stack([X, Y, Z], -1) @ rot(B['lon'] + B.get('pusing', 4) * t, 4).astype(np.float32)
        la = np.degrees(np.arcsin(np.clip(P[..., 1], -1, 1))); lo = np.degrees(np.arctan2(P[..., 0], P[..., 2])); h, w = G['bulan'].shape[:2]
        c = cv2.remap(G['bulan'], ((lo + 180) / 360 * w - .5).astype(np.float32), ((90 - la) / 180 * h - .5).astype(np.float32), cv2.INTER_AREA if r < 400 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 255
        L = np.clip((X * -.55 + Y * .5 + Z * .67) * 1.25, 0, 1)[..., None] ** .8
        c = np.clip((c - .42) * 1.75 + .42, 0, 1.2) * (.05 + 1.0 * L) * np.array([1.0, .99, .97], np.float32)
        ins = np.clip((1 - np.sqrt(r2)) * r + .5, 0, 1)[..., None]; hal = np.exp(-np.clip(np.sqrt(r2) - 1, 0, 9) * 7)[..., None] * (1 - ins) * .2
        out = out * (1 - ins) + c * ins + hal * np.array([1, .9, .8], np.float32)
    o = B['orion']; u = float(kunci(o, t, False))
    if u > 0:
        q = laluan(B); q = q * R + [cx, cy]; n = max(2, int(u * len(q)))
        pudar = float(np.clip(1 - (R - 260) / 300, 0, 1)); hx = np.array([61, 197, 255], np.float32) / 255
        tl = np.zeros((H, W), np.uint8); cv2.polylines(tl, [np.int32(q * 16)], False, 60, 3, cv2.LINE_AA, 4)
        m = np.zeros((H, W), np.uint8); cv2.polylines(m, [np.int32(q[:n] * 16)], False, 255, 7, cv2.LINE_AA, 4)
        cv2.circle(m, tuple(int(v * 16) for v in q[n - 1]), 13 * 16, 255, -1, cv2.LINE_AA, 4)
        m = np.maximum(m, tl).astype(np.float32) / 255 * pudar
        g = cv2.resize(cv2.GaussianBlur(cv2.resize(m, (W // 2, H // 2)), (0, 0), 8), (W, H))
        out = out * (1 - m[..., None]) + m[..., None] * (hx * .6 + .4) + g[..., None] * hx * 1.1
    return out

def bingkai(t):
    lon, lat, R, cy, cx = kamera(t); M = rot(lon, lat)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    X, Y = (xx - cx) / R, (cy - yy) / R; r2 = X * X + Y * Y
    Z = np.sqrt(np.clip(1 - r2, 0, 1)); inside = np.clip((1 - np.sqrt(r2)) * R + .5, 0, 1)
    P = np.stack([X, Y, Z], -1) @ M.astype(np.float32)
    la = np.degrees(np.arcsin(np.clip(P[..., 1], -1, 1))); lo = np.degrees(np.arctan2(P[..., 0], P[..., 2]))
    def samp(img):
        h, w = img.shape[:2]
        return cv2.remap(img, ((lo + 180) / 360 * w - .5).astype(np.float32), ((90 - la) / 180 * h - .5).astype(np.float32),
                         cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 255
    rel, land, night = samp(G['rel']), samp(G['land'])[..., None], samp(G['night'])
    sh = np.clip((rel - .52) * 1.9 + .55, .05, 1.5)[..., None]
    ocean = np.array([44, 20, 8], np.float32) / 255 * (0.75 + .5 * Z[..., None])
    tanah = np.array([104, 63, 32], np.float32) / 255 * sh          # BGR: biru keluli
    col = ocean * (1 - land) + tanah * land
    lum = np.clip(night[..., 2:3] - .05, 0, 1) ** 1.25 * 5.5
    zoomfade = np.clip(1.1 - np.log(R / 430) * .5, .12, 1)
    col += lum * np.array([.30, .68, 1.0], np.float32) * land * zoomfade
    L = np.clip(X * -.45 + Y * .45 + Z * .78, 0, 1)[..., None]
    col *= .35 + .85 * L
    # sempadan semua negara
    def proj(v, s=1.0, dy=0.0):
        q = v @ M.T; return q, np.stack([cx + q[:, 0] * R * s, cy - q[:, 1] * R * s + dy], 1)
    bl = np.zeros((H, W), np.uint8)
    for a in G['arcs']:
        q, p = proj(a)
        if q[:, 2].max() < 0 or p[:, 0].max() < 0 or p[:, 0].min() > W or p[:, 1].max() < 0 or p[:, 1].min() > H: continue
        vis = q[:, 2] > .03
        idx = np.flatnonzero(np.diff(np.r_[0, vis.astype(int), 0]))
        for s, e in zip(idx[::2], idx[1::2]):
            if e - s > 1: cv2.polylines(bl, [np.int32(p[s:e] * 16)], False, 255, 1 if R < 1500 else 2, cv2.LINE_AA, 4)
    col += (bl[..., None] / 255.) * np.array([.55, .42, .28], np.float32) * (.28 if R < 1500 else .5)
    # negara menyala, timbul
    glow = np.zeros((H, W, 3), np.float32); muka_m = np.zeros((H, W, 1), np.float32)
    for n in G['cfg']['negara']:
        k = kunci(n['kunci'], t)
        if k < .01: continue
        hx = n['warna'].lstrip('#'); c = np.array([int(hx[i:i + 2], 16) for i in (4, 2, 0)], np.float32) / 255
        tinggi = np.clip(R * .0085, 3, 30) * k
        def mask(dy):
            m = np.zeros((H, W), np.uint8)
            for p in G['neg'][n['id']]:
                rs = []
                for r in p:
                    q, s = proj(r, 1, dy)
                    if (q[:, 2] > 0).mean() < .6: rs = []; break
                    rs.append(np.int32(s * 16))
                if rs: cv2.fillPoly(m, rs, 255, cv2.LINE_AA, 4)
            return m.astype(np.float32)[..., None] / 255
        top = mask(-tinggi); side = np.zeros_like(top)
        for d in np.arange(0, tinggi, 1.5): side = np.maximum(side, mask(-d))
        bayang = cv2.GaussianBlur(side[..., 0], (0, 0), max(4, tinggi))[..., None]
        col *= 1 - .55 * k * np.roll(bayang, int(tinggi), 0) * (1 - side)
        col = col * (1 - side * k) + side * k * c * .32
        up = np.roll(sh, -int(tinggi), 0)
        muka = c * np.clip(.12 + .95 * up, .16, 1.15) + .02
        col = col * (1 - top * k) + top * k * muka
        muka_m = np.maximum(muka_m, top * k)
        ed = np.clip(top - cv2.erode(top[..., 0], np.ones((3, 3)), iterations=1 if R < 1500 else 2)[..., None], 0, 1)
        col += ed * k * (c * .5 + .35)
        g = cv2.GaussianBlur(cv2.resize(top[..., 0], (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 6 + R / 260)
        glow += cv2.resize(g, (W, H))[..., None] * c * k * .55
    # atmosfera + bintang
    d = np.sqrt(r2); atm = np.exp(-np.clip(d - 1, 0, 9) * R / 46) * (d >= 1) * .55
    rim = np.clip(1 - Z, 0, 1)[..., None] ** 4 * .55
    biru = np.array([1.0, .55, .18], np.float32)
    bg = np.zeros((H, W, 3), np.float32) + np.array([22, 9, 4], np.float32) / 255
    for x, y, b, s in G['stars']:
        cv2.circle(bg, (int((x + (lon % 360) * .6) % W), int(y)), int(s), (b, b * .95, b * .85), -1, cv2.LINE_AA)
    bg += atm[..., None] * biru
    ins = inside[..., None]
    out = bg * (1 - ins) + (col + rim * biru) * ins + glow * (1 - .8 * muka_m)
    if 'api' in G['cfg']: out = api(out, t, proj)
    if 'asap' in G['cfg']: out = asap(out, t, lo, la, ins)
    if 'bulan' in G['cfg']: out = bulan(out, t, cx, cy, R)
    out = lapisan(out, t, proj, R)
    # gelapkan atas dan bawah untuk tulisan
    v = np.ones(H, np.float32); y = np.arange(H)
    v *= 1 - .62 * np.clip(1 - y / 420, 0, 1); v *= 1 - .72 * np.clip((y - 1020) / 420, 0, 1)
    out *= v[:, None, None]
    out += np.random.default_rng(int(t * FPS)).normal(0, .006, (H, W, 1)).astype(np.float32)
    pins = {}
    for nm, ll in G['cfg'].get('pin', {}).items():
        q, p = proj(xyz(np.array([ll], float))); pins[nm] = [round(float(p[0, 0]), 1), round(float(p[0, 1]), 1), round(float(q[0, 2]), 3)]
    return (np.clip(out, 0, 1) * 255 + .5).astype(np.uint8), pins

def kerja(i):
    im, p = bingkai(i / FPS); return im.tobytes(), p

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
    if '--frame' in sys.argv:
        k = sys.argv.index('--frame'); init(cfg)
        cv2.imwrite(sys.argv[k + 2], np.hstack([cv2.resize(bingkai(float(t))[0], (540, 960), interpolation=cv2.INTER_AREA) for t in sys.argv[k + 1].split(',')])); sys.exit()
    N = round(cfg['durasi'] * FPS); pins = []
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-g', '1', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    with Pool(4, init, (cfg,)) as pool:
        for i, (b, p) in enumerate(pool.imap(kerja, range(N), 2)):
            ff.stdin.write(b); pins.append(p)
    ff.stdin.close(); ff.wait()
    json.dump({'fps': FPS, 'pin': pins}, open(out.rsplit('.', 1)[0] + '-pin.json', 'w'))
