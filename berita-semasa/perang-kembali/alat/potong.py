"""Foto asal -> keratan kertas (halftone hitam putih + sempadan kertas putih). Guna: python3 alat/potong.py <folder PNG hasil remove-background>"""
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
for k,w in(('trump',560),('eisenkot',560),('mojtaba',560)):
    b,a=png(k); o=cv2.imread(A+k+'.jpg'); o=cv2.resize(o,(b.shape[1],b.shape[0])); keratan(k,o,a,w)
# B-1: kelabu berbanding laut biru dan awan (GrabCut dengan tanda awal)
b=cv2.imread(A+'b1b.jpg'); h,w=b.shape[:2]; m=np.full((h,w),cv2.GC_BGD,np.uint8); R=w/2000
def pl(pts,v): cv2.fillPoly(m,[np.int32(np.array(pts)*w/390)],v)
pl([(36,76),(155,88),(178,64),(155,48),(155,38),(200,42),(203,14),(212,14),(212,42),(256,40),(256,50),(222,62),(246,88),(368,90),(368,106),(244,120),(210,150),(212,190),(190,214),(172,188),(170,150),(150,112),(36,92)],cv2.GC_PR_FGD)
pl([(165,85),(185,68),(215,68),(238,92),(225,112),(205,130),(192,195),(182,150),(172,118)],cv2.GC_FGD)
cv2.line(m,(int(45*w/390),int(84*w/390)),(int(160*w/390),int(99*w/390)),cv2.GC_FGD,8); cv2.line(m,(int(240*w/390),int(104*w/390)),(int(358*w/390),int(97*w/390)),cv2.GC_FGD,8)
cv2.grabCut(b,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK); keratan('b1',b,np.where((m&1)==1,255,0).astype(np.uint8),900,9)
# MOAB: badan jingga
b=cv2.imread(A+'moab.jpg'); H=cv2.cvtColor(b,cv2.COLOR_BGR2HSV); a=((H[...,0]<22)&(H[...,1]>150)&(H[...,2]>70)).astype(np.uint8)*255; a[:, :]=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((75,75),np.uint8)); keratan('moab',b,a,820,9,(70,140,240))
# Foto segi empat (bingkai dibuat dalam CSS)
def petak(k,x0,y0,x1,y1,w,warna=None):
    b=cv2.imread(A+k+'.jpg'); h,W=b.shape[:2]; b=b[int(y0*h):int(y1*h),int(x0*W):int(x1*W)]; b=cv2.resize(b,(w,round(b.shape[0]*w/b.shape[1])),interpolation=cv2.INTER_AREA)
    cv2.imwrite(O+k+'.jpg',nada(b,warna).clip(0,255).astype(np.uint8),[1,88]); print(k,b.shape)
petak('tehran',0,0,1,1,1000); petak('dubai',.15,0,.85,1,800); petak('mashhad',0,0,1,1,800); petak('telaviv',.1,0,1,1,800); petak('misil',.45,.08,.98,.93,800)
