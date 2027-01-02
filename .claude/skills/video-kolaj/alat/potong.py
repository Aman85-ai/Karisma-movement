"""Foto asal -> keratan kertas (halftone hitam putih + sempadan kertas putih). Ubah senarai di bawah. Guna: python3 alat/potong.py <folder PNG hasil remove-background>"""
import cv2,numpy as np,sys
S=sys.argv[1]; A='foto/asal/'; O='video/assets/foto/'; rng=np.random.default_rng(7)
def nada(b,warna=None,k=1.15):                       # kelabu kontras + titik cetakan surat khabar
    g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY); g=cv2.createCLAHE(1.6,(8,8)).apply(g).astype(float)/255; g=np.clip((g-.5)*k+.52,0,1)
    h,w=g.shape; y,x=np.mgrid[0:h,0:w]; p=5.0; r=np.pi/4; u=(x*np.cos(r)+y*np.sin(r))*2*np.pi/p; v=(-x*np.sin(r)+y*np.cos(r))*2*np.pi/p
    g=np.clip(g+(.10*(np.cos(u)+np.cos(v))*(1-np.abs(2*g-1))),0,1)[...,None]
    lo=np.array((34,28,26.)); hi=np.array((226,238,244.)) if warna is None else np.array(warna,float)
    return lo+(hi-lo)*g
def keratan(nama,b,a,lebar,tepi=11,warna=None,pad=26):  # a=alfa 0..255
    a=(a>127).astype(np.uint8)*255; n,l,st,_=cv2.connectedComponentsWithStats(a); a=np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8)
    y,x=np.where(a); b=b[y.min():y.max()+1,x.min():x.max()+1]; a=a[y.min():y.max()+1,x.min():x.max()+1]
    s=lebar/b.shape[1]; sz=(lebar,round(b.shape[0]*s)); b=cv2.resize(b,sz,interpolation=cv2.INTER_AREA); a=cv2.resize(a,sz,interpolation=cv2.INTER_AREA)
    b=cv2.copyMakeBorder(b,pad,pad,pad,pad,cv2.BORDER_REPLICATE); a=cv2.copyMakeBorder(a,pad,pad,pad,pad,cv2.BORDER_CONSTANT)
    a=cv2.GaussianBlur(a,(0,0),1.5); k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*tepi+1,)*2)
    l=cv2.GaussianBlur(cv2.dilate(a,k),(0,0),4); l=np.clip((l.astype(float)-110)*12,0,255)      # tepi gunting
    f=(a/255.)[...,None]; c=nada(b,warna)*f+np.array((232,243,248.))*(1-f)
    cv2.imwrite(O+nama+'.png',np.dstack([c,l]).clip(0,255).astype(np.uint8)); print(nama,c.shape)
def png(k): m=cv2.imread(f'{S}/c_{k}.png',-1); return m[...,:3],m[...,3]
def petak(k,x0,y0,x1,y1,w,warna=None):
    b=cv2.imread(A+k+'.jpg'); h,W=b.shape[:2]; b=b[int(y0*h):int(y1*h),int(x0*W):int(x1*W)]; b=cv2.resize(b,(w,round(b.shape[0]*w/b.shape[1])),interpolation=cv2.INTER_AREA)
    cv2.imwrite(O+k+'.jpg',nada(b,warna).clip(0,255).astype(np.uint8),[1,88]); print(k,b.shape)
def orang(k,w=560):                                  # foto/asal/<k>.jpg + c_<k>.png (remove-background) -> keratan
    b,a=png(k); o=cv2.imread(A+k+'.jpg'); keratan(k,cv2.resize(o,(b.shape[1],b.shape[0])),a,w)

# ---- UBAH DI SINI ----
# orang('trump')                                     # potret: buang latar dahulu
# petak('tehran',0,0,1,1,1000)                       # foto petak: nama, x0,y0,x1,y1 (pecahan gambar), lebar
# Benda yang gagal dengan remove-background (pesawat, bom): buat topeng sendiri dengan GrabCut atau julat warna HSV,
# lihat contoh B-1 dan MOAB dalam berita-semasa/perang-kembali/alat/potong.py
