#!/usr/bin/env python3
"""Atlas Kertas: peta rata potongan kertas (Mercator + kamera condong) -> MP4.
  python3 alat/atlas.py peta.json keluar.mp4            video penuh + <keluar>-pin.json
  python3 alat/atlas.py peta.json bahagian.mp4 --julat 37.6,48.5   render semula satu bahagian sahaja
  python3 alat/atlas.py peta.json x --frame 0,2,5 uji.png
JSON: durasi, kamera[{t,lon,lat,z,cy,condong,pusing}] (z = piksel setiap darjah longitud), negara[{id,warna,kunci}],
      garis[{dari,ke,mula,tiba,tamat,warna,angkat}], gelang[{t,di,warna}], titik[{di,mula,hilang}], pin{nama:[lon,lat]}"""
import json, sys, os, subprocess
import numpy as np, cv2
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glob import topo, kunci, smooth, D  # alat/glob.py
cv2.setNumThreads(1)
W, H, FPS = 1080, 1920, 30
bgr = lambda h: np.array([int(h.lstrip('#')[i:i + 2], 16) for i in (4, 2, 0)], np.float32) / 255
LAUT, LAUT2, KRIM, SEMPADAN = map(bgr, ('#2f8088', '#256a73', '#f0e4cb', '#a98d68'))

def merc(ll):
    la = np.radians(np.clip(ll[:, 1], -82, 83.5))
    return np.stack([ll[:, 0], -np.degrees(np.log(np.tan(np.pi / 4 + la / 2)))], 1)
def sambung(r):                     # sambung garisan yang melintasi longitud 180 dan kutub
    lo = np.unwrap(r[:, 0], period=360); la = r[:, 1]
    if abs(lo[-1] - lo[0]) > 180: lo = np.r_[lo, lo[-1], lo[0]]; la = np.r_[la, -90, -90]
    return np.stack([lo, la], 1)
def geser(m, dy, dx): return cv2.warpAffine(m, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
G = {}
def init(cfg):
    G['cfg'] = cfg; G['peta'] = {}
    for s in ('50m', '10m'):
        c, arcs = topo(f'{D}/countries-{s}.json', 'countries')
        krim = [q for q in c['643'] if 32 < q[0][:, 0].mean() < 37 and 44 < q[0][:, 1].mean() < 46.5]   # Crimea: Ukraine (PBB)
        c['804'] = c['804'] + krim; c['643'] = [q for q in c['643'] if not any(q is k for k in krim)]
        neg = {k: [[merc(sambung(r)).astype(np.float32) for r in p] for p in v] for k, v in c.items()}
        neg.pop('010', None)   # Antartika: Mercator tidak dapat memaparkannya dengan betul
        semua = [(p, p[0].min(0), p[0].max(0)) for v in neg.values() for p in v]
        G['peta'][s] = (neg, semua)
    rel = cv2.imread(f'{D}/SR_HR.tif', cv2.IMREAD_GRAYSCALE); G['rel'] = cv2.resize(rel, (10800, 5400), interpolation=cv2.INTER_AREA)
    q = np.random.default_rng(7); n = q.normal(0, 1, (1024, 1024)).astype(np.float32)   # serat kertas
    a = cv2.GaussianBlur(n, (0, 0), 1.1) * 1.9 + cv2.GaussianBlur(n, (0, 0), 7) * 7 + cv2.GaussianBlur(n, (41, 1), 9) * 2.5
    G['serat'] = np.clip(a * .016, -.08, .08)

def kamera(t):
    k = G['cfg']['kamera']; f = lambda n, d=None: kunci([[c['t'], c.get(n, d)] for c in k if d is not None or n in c], t)
    z = float(np.exp(kunci([[c['t'], np.log(c['z'])] for c in k], t))); x, y = merc(np.array([[f('lon'), f('lat')]], float))[0]
    c, p = np.radians(f('condong', 20.)), np.radians(f('pusing', 0.)); F = 2600.
    # satah peta -> skrin: gerak, putar, skala, condong, perspektif
    T = np.array([[z, 0, -x * z], [0, z, -y * z], [0, 0, 1]])
    R = np.array([[np.cos(p), -np.sin(p), 0], [np.sin(p), np.cos(p), 0], [0, 0, 1]])
    P = np.array([[F, 0, 0], [0, F * np.cos(c), 0], [0, -np.sin(c), F]])
    S = np.array([[1, 0, W / 2], [0, 1, f('cy', 860)], [0, 0, 1]])
    return S @ P @ R @ T, z
def ke(M, p):
    q = np.c_[p, np.ones(len(p))] @ M.T; return q[:, :2] / q[:, 2:]

def bingkai(t):
    M, z = kamera(t); C = G['cfg']; neg, semua = G['peta']['10m' if z > 22 else '50m']
    sudut = ke(np.linalg.inv(M), np.array([[0, 0], [W, 0], [0, H], [W, H]], float)); lo, hi = sudut.min(0) - 1, sudut.max(0) + 1
    def isi(m, ps, dy=0, garisan=None):
        for p, a, b in ps:
            for o in (-360, 0, 360):
                if b[0] + o < lo[0] or a[0] + o > hi[0] or b[1] < lo[1] or a[1] > hi[1]: continue
                rs = [np.int32(np.clip(ke(M, r + [o, 0]) + [0, dy], -9000, 9000) * 16) for r in p]
                if garisan is None: cv2.fillPoly(m, rs, 255, cv2.LINE_AA, 4)
                else: cv2.polylines(garisan, rs, True, 255, 2, cv2.LINE_AA, 4)
    darat = np.zeros((H, W), np.uint8); gar = np.zeros((H, W), np.uint8)
    isi(darat, semua); isi(None, semua, garisan=gar)
    L = darat.astype(np.float32)[..., None] / 255
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); iM = np.linalg.inv(M); w = iM[2, 0] * xx + iM[2, 1] * yy + iM[2, 2]
    mx = (iM[0, 0] * xx + iM[0, 1] * yy + iM[0, 2]) / w; my = (iM[1, 0] * xx + iM[1, 1] * yy + iM[1, 2]) / w
    lat = np.degrees(2 * np.arctan(np.exp(np.radians(-my))) - np.pi / 2)
    rel = cv2.remap(G['rel'], ((mx + 180) % 360 * 30).astype(np.float32), ((90 - lat) * 30).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 255
    # serat melekat pada peta: skala tukar setiap oktaf supaya saiznya kekal
    k = 2 ** np.round(np.log2(z)); ser = cv2.remap(G['serat'], ((mx * k) % 1024).astype(np.float32), ((my * k) % 1024).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)[..., None]
    jauh = cv2.distanceTransform(255 - darat, cv2.DIST_L2, 5)
    laut = LAUT2 + (LAUT - LAUT2) * np.exp(-jauh / 90)[..., None]
    for d, a in ((13, .5), (28, .33), (46, .2), (68, .11)):      # garisan gelombang atlas lama di sepanjang pantai
        laut = laut + (np.clip(1.5 - np.abs(jauh - d), 0, 1) * a)[..., None] * (KRIM - laut)
    st = 30 if z < 9 else 10 if z < 30 else 5                      # grid
    gx = np.abs((mx / st + .5) % 1 - .5) * st * z; gy = np.abs((lat / st + .5) % 1 - .5) * st * z
    laut = laut + (np.maximum(np.clip(1.4 - gx, 0, 1), np.clip(1.4 - gy, 0, 1)) * .16)[..., None] * (KRIM - laut)
    sh = cv2.GaussianBlur(darat, (0, 0), 9).astype(np.float32) / 255; laut = laut * (1 - .5 * geser(sh, 10, 7))[..., None]
    tanah = KRIM * np.clip(1 + (rel - .7) * .42, .74, 1.06)[..., None]
    g = gar.astype(np.float32)[..., None] / 255; tanah = tanah + g * .75 * (SEMPADAN - tanah)
    out = (laut * (1 - L) + tanah * L) * (1 + ser)
    # negara berita: potongan kertas berwarna yang terangkat
    for n in C['negara']:
        u = kunci(n['kunci'], t)
        if u < .01: continue
        ps = [(p, p[0].min(0), p[0].max(0)) for p in neg[n['id']]]; tg = float(np.clip(z * .42, 7, 20)) * u
        top = np.zeros((H, W), np.uint8); isi(top, ps, -tg); top = top.astype(np.float32) / 255
        by = np.zeros((H, W), np.uint8); isi(by, ps, tg * .5); by = geser(cv2.GaussianBlur(by, (0, 0), 4 + tg * .5), 0, int(tg * .7)).astype(np.float32) / 255
        sisi = np.zeros((H, W), np.uint8)
        for d in np.arange(0, tg, 2): isi(sisi, ps, -d)
        sisi = np.maximum(sisi.astype(np.float32) / 255, top)[..., None]; top = top[..., None]
        out = out * (1 - .55 * u * by[..., None]); c = bgr(n['warna'])
        out = out * (1 - sisi * u) + sisi * u * np.array([.80, .88, .93], np.float32) * .92          # tepi kertas putih
        dlm = cv2.erode(top[..., 0], np.ones((3, 3)), iterations=3 if z > 22 else 1)[..., None]
        muka = c * np.clip(1 + (geser(rel, -int(tg), 0) - .7) * .55, .7, 1.12)[..., None] * (1 + ser * 1.4)
        out = out * (1 - top * u) + top * u * (muka * dlm + (1 - dlm) * np.array([.86, .93, .97], np.float32))
    P = lambda ll: ke(M, merc(np.array([ll], float)))[0]
    def cat(m, c, k=1.0):
        nonlocal out
        m = m.astype(np.float32) / 255; s = geser(cv2.GaussianBlur(m, (0, 0), 5), 9, 5); out = out * (1 - .5 * k * s[..., None]); out = out * (1 - m[..., None] * k) + m[..., None] * k * c
    for g in C.get('garis', []):
        u = float(smooth((t - g['mula']) / (g['tiba'] - g['mula']))); k = float(np.clip((g['tamat'] - t) / .3, 0, 1))
        if u <= 0 or k <= 0: continue
        a, b = P(g['dari']), P(g['ke']); s = np.linspace(0, u, 120)[:, None]; L2 = np.hypot(*(b - a))
        q = a + (b - a) * s - np.array([[0, 1.]]) * np.sin(np.pi * s) * L2 * g.get('angkat', .25); m = np.zeros((H, W), np.uint8)
        j = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]                                  # garisan putus-putus
        for d in np.arange(0, j[-1], 34):
            e = np.stack([np.interp(np.linspace(d, min(d + 21, j[-1]), 6), j, q[:, i]) for i in (0, 1)], 1); cv2.polylines(m, [np.int32(e * 16)], False, 255, 10, cv2.LINE_AA, 4)
        if len(q) > 1:
            v = q[-1] - q[-4]; v = v / (np.hypot(*v) + 1e-6); n = np.array([-v[1], v[0]]); h = q[-1]
            cv2.fillPoly(m, [np.int32(np.array([h + v * 24, h - v * 14 + n * 21, h - v * 14 - n * 21]) * 16)], 255, cv2.LINE_AA, 4)
        cv2.circle(m, tuple(int(x * 16) for x in a), 11 * 16, 255, -1, cv2.LINE_AA, 4); cat(m, bgr(g['warna']), k)
    for l in C.get('gelang', []):
        for e0 in (0, .22):
            u = (t - l['t'] - e0) / .95
            if 0 < u < 1:
                m = np.zeros((H, W), np.uint8); e = 1 - (1 - u) ** 3; cv2.circle(m, tuple(int(x * 16) for x in P(l['di'])), int((10 + 105 * e) * 16), 255, max(2, int(13 * (1 - u))), cv2.LINE_AA, 4); cat(m, bgr(l['warna']), 1 - u ** 2)
    for d in C.get('titik', []):
        k = min(smooth((t - d['mula']) / .25), 1 - smooth((t - d['hilang']) / .2))
        if k > .02:
            x, y = P(d['di']); m = np.zeros((H, W), np.uint8); r = 13 * k; cv2.circle(m, (int(x * 16), int(y * 16)), int(r * 16), 255, -1, cv2.LINE_AA, 4)
            for a in range(0, 360, 45): cv2.line(m, (int(x * 16), int(y * 16)), (int((x + np.cos(np.radians(a)) * r * 1.5) * 16), int((y + np.sin(np.radians(a)) * r * 1.5) * 16)), 255, 4, cv2.LINE_AA, 4)
            cat(m, bgr('#1d2b40'))
    vg = ((xx / W - .5) ** 2 * .55 + (yy / H - .47) ** 2 * .5)[..., None]; out = out * (1 - vg)
    pins = {n: [round(float(v), 1) for v in P(ll)] for n, ll in C.get('pin', {}).items()}
    return (np.clip(out, 0, 1) * 255 + .5).astype(np.uint8), pins
def kerja(i):
    im, p = bingkai(i / FPS); return im.tobytes(), p
if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
    if '--frame' in sys.argv:
        k = sys.argv.index('--frame'); init(cfg); im = [cv2.resize(bingkai(float(t))[0], (432, 768), interpolation=cv2.INTER_AREA) for t in sys.argv[k + 1].split(',')]
        while len(im) % 5: im.append(im[-1] * 0)
        cv2.imwrite(sys.argv[k + 2], np.vstack([np.hstack(im[i:i + 5]) for i in range(0, len(im), 5)])); sys.exit()
    N = round(cfg['durasi'] * FPS); pins = []; I = range(N)
    if '--julat' in sys.argv: a, b = (round(float(x) * FPS) for x in sys.argv[sys.argv.index('--julat') + 1].split(',')); I = range(a, min(b, N))   # sebahagian sahaja
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '17', '-g', '15', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    with Pool(4, init, (cfg,)) as pool:
        for i, (b, p) in enumerate(pool.imap(kerja, I, 2)): ff.stdin.write(b); pins.append(p)
    ff.stdin.close(); ff.wait(); json.dump({'fps': FPS, 'pin': pins}, open(out.rsplit('.', 1)[0] + '-pin.json', 'w'))
