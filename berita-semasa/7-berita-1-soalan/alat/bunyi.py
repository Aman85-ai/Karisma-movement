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

def lengkung(n, masuk, keluar):             # masuk dan reda perlahan (saat)
    t = np.arange(n) / SR; return np.minimum(1, t / masuk) * np.minimum(1, (n / SR - t) / keluar)
def letak(d, acara):                        # susun bunyi pendek: [(saat, mono)]
    o = np.zeros(int(d * SR))
    for t, x in acara:
        i = int(t * SR); x = x[:max(0, len(o) - i)]; o[i:i + len(x)] += x
    return o
def dengung(d):                             # angkasa: nada rendah berlapis yang beralun
    t = masa(d); o = []
    for geser in (0, .6):
        x = sum(a * np.sin(2 * np.pi * f * t + geser * k + .5 * np.sin(2 * np.pi * (.15 + .07 * k) * t)) * (1 + .35 * np.sin(2 * np.pi * (.3 + .11 * k) * t + geser))
                for k, (f, a) in enumerate(((110, 1), (164.8, .7), (220.6, .6), (329.6, .35), (441, .18))))
        o.append(x / 3 + .25 * angin(d, lambda v: 500 + 500 * np.sin(np.pi * v), .5))
    return np.stack(o, 1) * lengkung(len(t), .6, .8)[:, None]
def sorak(d=2.0, orang=90):                 # stadium: ramai suara "aaa/ooo" + hingar orang ramai + tepukan
    t = masa(d); f = np.fft.rfftfreq(len(t), 1 / SR); o = np.zeros((len(t), 2))
    for _ in range(orang):
        f0 = rng.uniform(150, 420) * (1 + .12 * np.sin(np.pi * np.minimum(1, t / d * rng.uniform(.8, 1.3))) + .02 * np.sin(2 * np.pi * rng.uniform(4, 7) * t + rng.uniform(0, 6)))
        ph = np.cumsum(f0) / SR + rng.uniform(); x = 2 * (ph % 1) - 1 + .25 * rng.standard_normal(len(t))
        F1, F2 = ((800, 1250), (550, 950), (700, 1700))[rng.integers(3)]; g = rng.uniform(.9, 1.15)
        X = np.fft.rfft(x) * (np.exp(-.5 * ((f - F1 * g) / 130) ** 2) + .6 * np.exp(-.5 * ((f - F2 * g) / 180) ** 2) + .2 * np.exp(-.5 * ((f - 2800 * g) / 350) ** 2))
        a = rng.uniform(0, .45); e = np.clip((t - a) / .3, 0, 1) * rng.uniform(.4, 1)
        o += pan(np.fft.irfft(X, len(t)) * e, rng.uniform(-.9, .9))
    o /= np.abs(o).max()
    for c in (0, 1):
        o[:, c] += .35 * puncak(tapis(rng.standard_normal(len(t)), 500, 3000)) * np.minimum(1, t / .4)
        tepuk = letak(d, [(rng.uniform(.1, d - .1), tapis(rng.standard_normal(1200), 900, 4000) * np.exp(-np.arange(1200) / 160) * rng.uniform(.3, 1)) for _ in range(260)])
        o[:, c] = gema(o[:, c] + .35 * puncak(tepuk), .8, .3)[:len(t)]
    return o * lengkung(len(t), .15, .9)[:, None]
def gemuruh(d):                             # runtuhan: rendah, bergolek, reda sebelum jumlah korban
    t = masa(d); x = puncak(tapis(rng.standard_normal(len(t)), 90, 380)); g = tapis(rng.standard_normal(len(t)), .5, 9)
    batu = letak(d, [(rng.uniform(.05, d * .6), tapis(rng.standard_normal(3600), 150, 900) * np.exp(-np.arange(3600) / 700) * rng.uniform(.2, .8)) for _ in range(28)])
    return pan((x * (1 + .8 * puncak(g)) + .6 * puncak(batu)) * lengkung(len(t), .2, .8), 0)
def hujan(d):                               # desir + titisan
    t = masa(d); o = []
    for _ in (0, 1):
        x = puncak(tapis(rng.standard_normal(len(t)), 900, 7000)) * .5
        titis = letak(d, [(rng.uniform(0, d - .02), np.sin(2 * np.pi * rng.uniform(1800, 5200) * np.arange(700) / SR) * np.exp(-np.arange(700) / 110) * rng.uniform(.05, .5) ** 1.5) for _ in range(int(d * 260))])
        o.append(x + puncak(titis) * .6)
    return np.stack(o, 1) * lengkung(len(t), .35, .5)[:, None]
def klik(f=1900, k=130, d=.06):
    t = masa(d); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.52 * t)) * np.exp(-t * k) * np.minimum(1, t * 2500)
def meter(d=1.15, n=24):                    # detik makin rapat dan makin tinggi sehingga 521
    return pan(letak(d + .1, [(d * (k / n) ** .6, klik(900 + 900 * k / n) * (.45 + .55 * k / n)) for k in range(1, n + 1)]), 0)
def jam(d=1.75, n=7):                       # tik, tok; tik terakhir tepat pada "48"
    return pan(letak(d + .4, [(d * k / n, klik(2300 if k % 2 else 1700, 90, .09) * (1.6 if k == n else 1)) for k in range(1, n + 1)]), 0)
def digital():                              # kad teknologi: dua nada naik + sapuan
    t = masa(.1); n = lambda f: np.sin(2 * np.pi * f * t + 1.2 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 32) * np.minimum(1, t * 900)
    return pan(puncak(gema(letak(.3, [(0, n(880)), (.075, n(1318)), (.15, n(1760) * .7)]), .3, .15)), -.2, .2)
def tik(f):                                 # kiraan 3-2-1
    t = masa(.22); return pan((np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 20) * np.minimum(1, t * 900), 0)
def kaca(d=1.3):                            # pecah: hentaman, kemudian serpihan berdenting jatuh
    def s(f, k): t = masa(.35); return np.sin(2 * np.pi * f * t) * np.exp(-t * k)
    o = [letak(d, [(0, puncak(tapis(rng.standard_normal(9600), 1800, 11000)) * np.exp(-np.arange(9600) / 1300) * 1.5)]
              + [(rng.exponential(.22), s(rng.uniform(2200, 7800), rng.uniform(14, 45)) * rng.uniform(.05, .4)) for _ in range(75)]) for _ in (0, 1)]
    return np.stack(o, 1) * lengkung(int(d * SR), .001, .3)[:, None]
def bunga(x):                               # satu bunga api: dentum kecil + gemersik; x = kedudukan pada skrin
    t = masa(1.3); b = puncak(tapis(rng.standard_normal(len(t)), 100, 700)) * np.exp(-t * 13) * np.minimum(1, t * 500)
    r = letak(1.3, [(rng.uniform(.25, 1.1), tapis(rng.standard_normal(500), 1800, 9000) * np.exp(-np.arange(500) / 60) * rng.uniform(.05, .22)) for _ in range(55)])
    return pan(puncak(gema(b + r * np.exp(-t * 1.2), .9, .35)), x)

def alas(d, senyap):                        # alas ambien berita: akord lembut bertindih, tiada rentak; hampir senyap pada `senyap`
    t = masa(d); o = np.zeros((len(t), 2)); L = 11.5
    AK = [(130.81, 196.0, 293.66, 329.63), (110.0, 220.0, 261.63, 392.0), (87.31, 174.61, 261.63, 329.63), (98.0, 196.0, 293.66, 392.0)]
    for n in range(int(d / L) + 2):
        a = n * L - 2; e = np.clip((t - a) / 3.5, 0, 1) * np.clip((a + L + 3.5 - t) / 3.5, 0, 1); m = e > 0
        if not m.any(): continue
        e = np.sin(e[m] * np.pi / 2) ** 2; tt = t[m]
        for k, f in enumerate(AK[n % 4]):
            for c in (0, 1):
                f2 = f * (1 + (.0011 if c else -.0011) * (k + 1)); al = 1 + .25 * np.sin(2 * np.pi * (.07 + .03 * k) * tt + c + k)
                o[m, c] += e * al * (np.sin(2 * np.pi * f2 * tt) + .4 * np.sin(4 * np.pi * f2 * tt) + .15 * np.sin(6 * np.pi * f2 * tt)) * (.9, .8, .55, .4)[k]
    g = np.ones(len(t)); a, b = senyap
    g = np.interp(t, [0, a - .9, a + .3, b - .2, b + 1.4, d], [1, 1, db(-16), db(-16), 1, 1])
    return o * g[:, None] * lengkung(len(t), .35, 2.0)[:, None]
def garisbunyi(d, a=-.3, b=.3): return luncur(d, a, b)

# (mula dalam saat VIDEO, bunyi, aras dB: RMS 100 ms paling kuat; suara sekitar -14)
ACARA = [
    (0.0, lambda: alas(92.6, (42.3, 52.1)), -30),
    (0.02, cap, -21),
    *[(.5 + k * .11, (lambda k=k: pan(klik(900 + 70 * k, 70, .08), -.3 + k * .1)), -30) for k in range(7)], (5.45, ding, -29),
    (4.95, lambda: whoosh(1.5, .55, 160, 600), -30),
    # peralihan negara: whoosh kecil; cap semasa nombor mendarat
    *[(t, lambda: whoosh(1.5, .55, 170, 700), -27) for t in (7.44, 16.80, 24.80, 33.28, 62.80, 70.32)], (42.24, lambda: whoosh(1.5, .55, 130, 380), -35), (51.91, lambda: whoosh(1.7, .55, 150, 550), -30),
    (84.46, lambda: whoosh(1.6, .55, 170, 700), -27),
    *[(t, cap, -24) for t in (8.27, 17.63, 25.63, 34.11, 52.74, 63.63, 71.15)],
    (12.0, cap, -24), (14.5, cap, -25), (19.05, lambda: garisbunyi(1.4, .1, -.1), -30), (20.9, lambda: harga(1.1, 25, 35, 1), -25), (22.0, ding, -28),
    (26.25, lambda: garisbunyi(1.5, .3, -.2), -31), (28.25, lambda: meter(1.3, 26), -27), (30.15, lambda: pan(letak(1.3, [(k * .1, klik(1500 + 40 * k, 90)) for k in range(11)]), -.1), -31),
    (34.68, lambda: jam(1.75, 7), -26),
    (57.56, cap, -27), (61.1, lambda: harga(1.0, 61, 81, 2), -29), (64.35, lambda: garisbunyi(.9), -32),
    (74.45, cap, -21), (80.28, cap, -24),
    *[(85.5 + k * .13, (lambda k=k: pan(klik(900 + 80 * k, 70, .08), 0)), -28) for k in range(7)], (89.1, ding, -28),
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
