#!/usr/bin/env python3
"""Langkah 1: tukar bahan asal (bahan/) kepada klip SDR 1080x1920 30fps dan satu trek audio.
Fail asal hanya dibaca. Perlu FFmpeg, numpy dan Pillow.
  python3 sediakan.py            semua
  python3 sediakan.py kaunter    satu klip (atau: audio)"""
import subprocess as sp, sys, json, re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageDraw
D = Path(__file__).parent; B = D/"bahan"; C = D/"assets/clips"; C.mkdir(parents=True, exist_ok=True)
W, H = 1080, 1920
SDR = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
       "zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
# Gred warna: angkat ton tengah sedikit, kontras lembut, warna semula jadi
G_HDR = "eq=gamma=1.16:contrast=1.07:saturation=1.06"
G_SDR = "eq=gamma=1.05:contrast=1.04:saturation=1.03,colorbalance=bm=0.03:gm=-0.01,unsharp=5:5:0.45"
G_PENTAS = "eq=gamma=1.13:contrast=1.05:saturation=1.02,colorbalance=bm=0.05:gm=-0.012:bh=0.03,unsharp=5:5:0.45"
ENC = ["-c:v","libx264","-preset","medium","-crf","15","-pix_fmt","yuv420p","-g","15","-r","30",
       "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart"]
# nama: (fail, mula, tempoh sumber, HDR?, crop "w:h:x:y" pada 1080x1920, faktor perlahan)
KLIP = {
 "pembuka": ("IMG_9976.mp4", 25.7, 3.25, 0, None, 1),
 "kaunter": ("IMG_9932.mov", 3.3, 3.35, 1, None, 1),
 "dua":     ("IMG_9951.mov", 0.1, 3.25, 1, None, 1),
 "perlahan":("IMG_9932.mov", 0.3, 1.425, 1, "765:1360:60:480", 2),  # potong nombor lama; sumber 60fps
 "gaya":    ("IMG_9976.mp4", 13.0, 2.85, 0, None, 1),
 "penyanyi":("IMG_9976.mp4", 19.5, 2.25, 0, None, 1),
 "kumpulan":("IMG_9958.mp4", 2.5, 4.75, 0, None, 1),
 "visit":   ("IMG_9959.mp4", 9.7, 6.25, 0, None, 1),
}
def ff(*a, **k): return sp.run(["ffmpeg","-v","error","-y",*map(str,a)], check=True, **k)
def vf(n):
    f,s,t,hdr,crop,slow = KLIP[n]; v=[]
    if slow!=1: v.append(f"setpts={slow}*PTS")
    v.append("fps=30")
    v.append(f"scale={W}:{H}:flags=lanczos")
    if hdr: v.append(SDR)
    v.append(G_HDR if hdr else G_PENTAS if n in ("penyanyi","kumpulan","visit") else G_SDR)
    if crop: v += [f"crop={crop}", f"scale={W}:{H}:flags=lanczos"]
    return ",".join(v)
def klip(n):
    f,s,t,_,_,slow = KLIP[n]
    if n=="kaunter": return kaunter()
    ff("-ss",s,"-t",t,"-i",B/f,"-an","-vf",vf(n),"-t",t*slow,*ENC,C/f"{n}.mp4")

def kabur(im, kotak, r, bulu=6, elips=False):
    """Kaburkan satu kawasan dengan tepi lembut."""
    if kotak[2]<0 or kotak[0]>im.width: return im
    m=Image.new("L",im.size,0); d=ImageDraw.Draw(m)
    (d.ellipse if elips else d.rectangle)(kotak,fill=255)
    x0,y0,x1,y1=[int(v) for v in kotak]; p=3*r+2*bulu
    b=(max(0,x0-p),max(0,y0-p),min(im.width,x1+p),min(im.height,y1+p))
    if b[2]<=b[0] or b[3]<=b[1]: return im
    s=im.crop(b); mk=m.filter(ImageFilter.GaussianBlur(bulu/2)).crop(b)
    im.paste(Image.composite(s.filter(ImageFilter.GaussianBlur(r)),s,mk),b[:2]); return im

def ncc(g, t, cx, cy, rx, ry):
    """Cari templat t (kelabu) dalam g di sekitar (cx,cy); pulangkan kedudukan dan skor."""
    th,tw=t.shape; t0=t-t.mean(); tn=np.sqrt((t0**2).sum()); best=(-1,cx,cy)
    for y in range(max(0,cy-ry),min(g.shape[0]-th,cy+ry)+1):
        for x in range(max(0,cx-rx),min(g.shape[1]-tw,cx+rx)+1):
            q=g[y:y+th,x:x+tw]; q0=q-q.mean(); s=(q0*t0).sum()/(tn*np.sqrt((q0**2).sum())+1e-6)
            if s>best[0]: best=(s,x,y)
    return best[1],best[2],best[0]
def kaunter():
    """Jejak papan bulat dan papan HAWK, kemudian kaburkan HAWK, nombor lama dan muka bayi."""
    f,s,t,*_=KLIP["kaunter"]
    raw=sp.run(["ffmpeg","-v","error","-ss",str(s),"-t",str(t),"-i",str(B/f),"-an","-vf",vf("kaunter"),
                "-f","rawvideo","-pix_fmt","rgb24","-"],check=True,stdout=sp.PIPE).stdout
    F=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3); N=len(F); q=3
    g=[np.asarray(Image.fromarray(x).convert("L").resize((W//q,H//q),Image.BOX),np.float32) for x in F]
    def jejak(k0, kotak):
        x,y,w,h=[v//q for v in kotak]; tp=g[k0][y:y+h,x:x+w]; pos={k0:(x,y)}
        for arah in (1,-1):
            a,b=x,y; v=0; k=k0+arah
            while 0<=k<N:
                nx,ny,sc=ncc(g[k],tp,a+v,b,9,5)
                if sc<.6: break
                v=nx-a; a,b=nx,ny; pos[k]=(a,b); k+=arah
        return {k:(a*q,b*q) for k,(a,b) in pos.items()}
    # Bingkai templat dikira dari masa mula 3.3s
    bulat=jejak(24,(500,425,125,185)); h1=jejak(46,(500,630,222,72)); h2=jejak(90,(576,652,229,64))
    print("kaunter:",{n:(min(d),max(d)) for n,d in dict(bulat=bulat,hawk1=h1,hawk2=h2).items()},"daripada",N)
    # Kedudukan HAWK pertama bagi setiap bingkai; isi jurang dengan anggaran lurus
    asas={}
    for k in range(N):
        if k in h1: asas[k]=h1[k]
        elif k in bulat: asas[k]=(bulat[k][0]+472,bulat[k][1]+205)
        elif k in h2: asas[k]=(h2[k][0]-1029,h2[k][1]-20)
    ks=sorted(asas); ax=np.interp(range(N),ks,[asas[k][0] for k in ks]); ay=np.interp(range(N),ks,[asas[k][1] for k in ks])
    p=sp.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-",
                *ENC,str(C/"kaunter.mp4")],stdin=sp.PIPE)
    for k in range(N):
        im=Image.fromarray(F[k]); x,y=ax[k],ay[k]
        bx=bulat.get(k,(x-472,y-205)); hx=h2.get(k,(x+1029,y+20))
        kabur(im,(bx[0]+18,bx[1]+128,bx[0]+124,bx[1]+174),9)            # nombor lama
        kabur(im,(x-8,y-10,x+234,y+82),15)                              # HAWK kiri
        kabur(im,(hx[0]-10,hx[1]-12,hx[0]+242,hx[1]+78),15)             # HAWK kanan
        cx,cy=(hx[0]-563,hx[1]+167) if k in h2 else (x+438,y+205)       # muka bayi
        kabur(im,(cx-60,cy-60,cx+60,cy+60),14,10,True)
        p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait()==0

def gambar(n):
    if n=="pejabat":                      # potong papan Hertz di kanan
        im=ImageOps.exif_transpose(Image.open(B/"IMG_9968.jpg")).convert("RGB")
        kabur(im,(468,1002,730,1104),17); im=im.crop((145,96,1540,2576))
    else:                                 # logo Hawk pada baju dan kad ID
        im=ImageOps.exif_transpose(Image.open(B/"IMG_9957.jpg")).convert("RGB")
        kabur(im,(1074,1418,1142,1452),7,4); kabur(im,(990,1474,1034,1546),7,4)
        im=im.crop((240,290,1526,2576))
    im.resize((1296,2304),Image.LANCZOS).save(C/f"{n}.jpg",quality=93)

# Audio asal sahaja: (fail, mula sumber, mula video, tamat video). Tindih = crossfade.
AUDIO=[("IMG_9976.mp4",0.0,0.0,21.75),("IMG_9958.mp4",2.25,21.25,26.25),
       ("IMG_9959.mp4",9.45,25.75,32.25),("IMG_9976.mp4",21.75,31.75,38.5)]
JUMLAH=38.5
def audio():
    a=[];c=[];XF=.5
    for i,(f,s,t0,t1) in enumerate(AUDIO):
        d=t1-t0; a+=["-ss",s,"-t",d,"-i",B/f]
        lufs=float(re.findall(r"I:\s+(-[\d.]+)",sp.run(["ffmpeg","-hide_banner","-ss",str(s),"-t",str(d),"-i",str(B/f),
             "-vn","-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr)[-1])
        e=2.8 if i==len(AUDIO)-1 else XF
        c.append(f"[{i}:a:0]aresample=48000,aformat=channel_layouts=stereo,highpass=f=70,volume={-18-lufs:.2f}dB,"
                 f"afade=t=in:d={.15 if i==0 else XF}:curve=qsin,afade=t=out:st={d-e}:d={e}:curve=qsin,adelay={int(t0*1000)}:all=1[a{i}]")
    mix="".join(f"[a{i}]" for i in range(len(AUDIO)))
    base=";".join(c)+f";{mix}amix=inputs={len(AUDIO)}:normalize=0,apad,atrim=0:{JUMLAH}"
    T="loudnorm=I=-15:TP=-1.5:LRA=11"
    r=sp.run(["ffmpeg","-hide_banner","-y",*map(str,a),"-filter_complex",base+f",{T}:print_format=json","-f","null","-"],capture_output=True,text=True,check=True)
    j=json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}")+1])
    m=":".join(f"measured_{k}={j[v]}" for k,v in dict(I="input_i",TP="input_tp",LRA="input_lra",thresh="input_thresh").items())
    ff(*a,"-filter_complex",base+f",{T}:{m}:linear=true","-ar",48000,D/"assets/audio.wav")

if __name__=="__main__":
    J={**{n:(lambda n=n:klip(n)) for n in KLIP},"pejabat":lambda:gambar("pejabat"),"pasukan":lambda:gambar("pasukan"),"audio":audio}
    pilih=sys.argv[1:] or list(J)
    with ThreadPoolExecutor(3) as e:
        for n,r in [(n,e.submit(J[n])) for n in pilih]: r.result(); print("siap",n)
