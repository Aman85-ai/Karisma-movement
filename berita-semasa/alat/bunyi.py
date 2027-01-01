#!/usr/bin/env python3
"""Kesan bunyi buatan sendiri (numpy sahaja, tiada fail berhak cipta) di bawah suara, dengan ducking.
Guna: python3 alat/bunyi.py <video.mp4> <keluar.mp4> [tamat_saat]
Masa dalam ACARA ialah saat dalam video PENUH. Gambar disalin tanpa ubah; suara asal tidak diubah."""
import subprocess, sys
import numpy as np
SR = 48000
rng = np.random.default_rng(2027)

def masa(d): return np.arange(int(d * SR)) / SR
def db(x): return 10 ** (x / 20)
def puncak(x): return x / (np.abs(x).max() + 1e-9)
def tapis(x, lo, hi):                       # penapis jalur lembut (FFT)
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(F / (1 + (f / hi) ** 6) * (1 - 1 / (1 + (f / lo) ** 4)), len(x))
def angin(d, frek, lebar=0.55):             # hingar yang pusat frekuensinya bergerak: frek(u), u = 0..1
    n = int(d * SR); N = 2048; H = 512; win = np.hanning(N); x = rng.standard_normal(n + 2 * N); o = np.zeros(n + 2 * N)
    f = np.fft.rfftfreq(N, 1 / SR) + 1
    for i in range(0, n + N, H):
        c = frek(min(1, max(0, (i - N / 2) / n)))
        G = np.exp(-0.5 * (np.log(f / c) / lebar) ** 2) / np.sqrt(c)
        o[i:i + N] += np.fft.irfft(np.fft.rfft(x[i:i + N] * win) * G) * win
    return puncak(o[N // 2:N // 2 + n])
def gema(x, d=0.9, campur=0.35):            # ruang jauh
    t = masa(d); ir = tapis(rng.standard_normal(len(t)) * np.exp(-5 * t / d), 120, 2500); m = len(x) + len(ir)
    w = np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m); y = np.zeros(m); y[:len(x)] = x
    return y + puncak(w) * campur * np.abs(x).max()
def kuat(x):                                # RMS 100 ms paling kuat dalam jalur pembesar suara telefon (200 Hz ke atas)
    m = x.mean(1) if x.ndim > 1 else x; z = tapis(np.pad(m, 4800), 200, 9000); n = len(z) // 2400
    r = (z[:n * 2400].reshape(-1, 2400) ** 2).mean(1); return 20 * np.log10(np.sqrt(np.convolve(r, [.5, .5], 'valid').max()) + 1e-6)
def pan(x, a, b=None):                      # -1 kiri, 1 kanan; bergerak dari a ke b
    p = (np.linspace(a, a if b is None else b, len(x)) + 1) * np.pi / 4
    return np.stack([x * np.cos(p), x * np.sin(p)], 1) * 1.2

def whoosh(d, p=0.7, f0=180, f1=900):       # zoom: naik sehingga bahagian p, kemudian reda
    u = masa(d) / d; e = np.where(u < p, (u / p) ** 2.2, np.cos((u - p) / (1 - p) * np.pi / 2) ** 2)
    return pan(puncak(angin(d, lambda v: f0 + (f1 - f0) * np.exp(-((v - p) / .3) ** 2)) * e), 0)
def dum(d=0.8, f=62):                       # hentaman lembut; harmonik supaya kedengaran pada pembesar suara telefon
    t = masa(d); fr = f * (1 + 1.2 * np.exp(-t * 28)); ph = 2 * np.pi * np.cumsum(fr) / SR
    x = (.6 * np.sin(ph) + .8 * np.sin(2 * ph) + .6 * np.sin(3 * ph) + .35 * np.sin(5 * ph)) * np.exp(-t * 6.5) * np.minimum(1, t * 250)
    return pan(puncak(x), 0)
def luncur(d, a, b):                        # garisan serangan: makin laju dan kuat, bergerak dari a ke b
    u = masa(d) / d; x = angin(d, lambda v: 350 + 1500 * v ** 1.6, .4) * .8 + angin(d, lambda v: 160 + 200 * v, .5) * .5
    return pan(puncak(x * (.12 + .88 * u ** 1.8) * np.minimum(1, (1 - u) * 25) * np.minimum(1, u * 12)), a, b)
def dentum(d=1.5):                          # dentuman jauh, bukan letupan dekat
    t = masa(d); x = puncak(tapis(rng.standard_normal(len(t)), 90, 420)) * np.exp(-t * 4.2) + dum(d, 50)[:, 0] * .7
    return pan(puncak(gema(x * np.minimum(1, t * 120))), .1)
def cap():                                  # cop getah
    t = masa(.35); x = puncak(tapis(rng.standard_normal(len(t)), 300, 2600)) * np.exp(-t * 55) * .7 + dum(.35, 105)[:, 0]
    return pan(puncak(x * np.minimum(1, t * 900)), 0)
def harga(d=0.9, v0=72, v1=118, langkah=2): # detik ikut nombor pada skrin, nada naik ikut harga (ease power2.inOut)
    o = np.zeros(int((d + .2) * SR)); n = int((v1 - v0) / langkah)
    for k in range(1, n + 1):
        p = k / n; u = (p / 4) ** (1 / 3) if p < .5 else 1 - ((1 - p) * 2) ** (1 / 3) / 2
        t = masa(.07); f = 520 * 2 ** (1.25 * p)
        x = (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 60) * np.minimum(1, t * 900) * (.5 + .5 * p)
        i = int(u * d * SR); o[i:i + len(x)] += x[:len(o) - i]
    return pan(puncak(o), .25)
def ding(f=1237):
    t = masa(1.1); x = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * k) for m, a, k in ((1, 1, 4.5), (2, .45, 7), (2.99, .25, 11)))
    return pan(puncak(gema(x * np.minimum(1, t * 700), .5, .15)), .25)

# (mula dalam saat, bunyi, aras dB: RMS 100 ms paling kuat; suara sekitar -14)
ACARA = [
    # Babak 1: zoom ke Venezuela
    (4.50, lambda: whoosh(1.9, .72), -22), (5.95, lambda: dum(), -20),
    # Babak 2: undur dari Venezuela, garisan ke Iran, dentuman, zoom Hormuz, cap, harga minyak
    (10.25, lambda: whoosh(1.2, .5, 160, 600), -28),
    (11.75, lambda: luncur(1.2, -.8, .25), -20),
    (12.95, lambda: dentum(), -18), (13.25, lambda: dentum(1.2), -22), (13.60, lambda: dentum(1.2), -24),
    (14.85, lambda: whoosh(1.1, .65, 180, 800), -26),
    (16.06, cap, -20),
    (16.80, harga, -22), (17.70, ding, -24),
]

def utama(masuk, keluar, tamat=None):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', masuk, *(['-t', str(tamat)] if tamat else []), '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    s = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(float); fx = np.zeros_like(s)
    for t, buat, aras in ACARA:
        i = int(t * SR)
        if i >= len(s): continue
        x = buat(); x = np.stack([tapis(c, 85, 15000) for c in x.T], 1); x = x * db(aras - kuat(x)); x = x[:len(s) - i]; fx[i:i + len(x)] += x
    if tamat: fx[-int(.15 * SR):] *= np.linspace(1, 0, int(.15 * SR))[:, None]
    # ducking: kesan bunyi turun sehingga 4 dB semasa suara berbunyi
    B = 480; r = np.sqrt((s[:len(s) // B * B].reshape(-1, B, 2) ** 2).mean((1, 2))); g = []; e = 0
    for v in r: e = e + (v - e) * (.5 if v > e else .06); g.append(1 - .37 * min(1, e / db(-26)))
    g = np.interp(np.arange(len(s)), np.arange(len(g)) * B, g)[:, None]
    fx *= g
    # had puncak: hanya kesan bunyi yang dikecilkan, suara tidak disentuh
    ruang = np.clip(db(-1) - np.abs(s), 0, None); fx = np.clip(fx, -ruang, ruang); y = s + fx
    print('sampel bunyi yang dihadkan:', round(100 * (np.abs(fx) >= ruang - 1e-9).mean(), 3), '%')
    for t, _, aras in ACARA:                 # laporan: aras sebenar selepas ducking, berbanding suara pada saat itu
        i = int(t * SR); j = i + int(1.9 * SR)
        if i < len(s): print(f'{t:6.2f}s  bunyi {kuat(fx[i:j]):6.1f} dB   suara {kuat(s[i:j]):6.1f} dB')
    print('puncak', round(20 * np.log10(np.abs(y).max()), 1), 'dB')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', masuk, '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    *(['-t', str(tamat)] if tamat else []), '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', keluar], input=y.astype(np.float32).tobytes(), check=True)

if __name__ == '__main__':
    utama(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else None)
