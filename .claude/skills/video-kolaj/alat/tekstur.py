"""Jana tekstur kertas (numpy). Guna: python3 alat/tekstur.py"""
import numpy as np,cv2
rng=np.random.default_rng(3)
def t(n,rgb,w=1080,h=1920,kuat=9,serat=900,gelap=.16):
    g=rng.normal(0,1,(h,w)); g=.5*g+2.2*cv2.GaussianBlur(rng.normal(0,1,(h,w)),(0,0),2)+14*cv2.GaussianBlur(rng.normal(0,1,(h,w)),(0,0),30)
    f=np.zeros((h,w),np.float32)
    for _ in range(serat):
        x,y=rng.integers(0,w),rng.integers(0,h); a=rng.uniform(0,6.3); L=rng.uniform(8,34); cv2.line(f,(x,y),(int(x+L*np.cos(a)),int(y+L*np.sin(a))),float(rng.choice([-1,1])*rng.uniform(.4,1.3)),1,cv2.LINE_AA)
    Y,X=np.mgrid[0:h,0:w]; v=1-gelap*(((X/w-.5)*2)**2+((Y/h-.5)*2)**2)/2
    cv2.imwrite(f'video/assets/{n}.jpg',np.clip((np.array(rgb[::-1],float)+(g*kuat*.45+f*kuat)[...,None])*v[...,None],0,255).astype(np.uint8),[1,86])
t('krim',(240,229,204)); t('kraf',(196,164,118),kuat=11,serat=2600); t('biru',(38,62,88),kuat=8); t('merah',(186,48,32),kuat=9); t('hitam',(24,23,22),kuat=5,gelap=.3); t('gabus',(150,108,68),kuat=20,serat=9000,gelap=.3)
