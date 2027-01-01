"""Tekstur kertas berulang (512 px) -> assets/kertas.png"""
import numpy as np, cv2, os
r=np.random.default_rng(7);n=512
f=np.hypot(*np.meshgrid(np.fft.fftfreq(n),np.fft.fftfreq(n)))+1e-4
def h(p): x=np.fft.ifft2(np.fft.fft2(r.standard_normal((n,n)))/f**p).real; return (x-x.mean())/x.std()
g=128+h(.25)*7+h(1.0)*5
cv2.imwrite(os.path.join(os.path.dirname(__file__),'../assets/kertas.png'),np.clip(g,0,255).astype(np.uint8))
