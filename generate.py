"""Sample a periodic random wave texture by filtering 2D Fourier coefficients."""
import argparse
from pathlib import Path
import numpy as np

def sample(seed=42,size=96):
    rng=np.random.default_rng(seed)
    white=rng.standard_normal((size,size))
    kx=np.fft.rfftfreq(size)[None,:]
    ky=np.fft.fftfreq(size)[:,None]
    radius=np.hypot(kx,ky)
    # A frequency band sets wavelength; an angular weight favours long crests.
    band=np.exp(-.5*((radius-.065)/.024)**2)
    direction=.2+.8*(abs(ky)/np.maximum(radius,1e-9))**4
    spectrum=np.fft.rfft2(white)*band*direction
    spectrum[0,0]=0
    return np.fft.irfft2(spectrum,s=white.shape,axes=(0,1))

def ppm(path,wave):
    normalized=(np.tanh(wave/max(wave.std(),1e-9)*.7)+1)/2
    dark=np.array([7,29,52])
    light=np.array([138,224,230])
    rgb=np.round(dark+normalized[:,:,None]*(light-dark)).astype(np.uint8)
    h,w=normalized.shape
    path.write_bytes(f"P6\n{w} {h}\n255\n".encode()+rgb.tobytes())

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--seed",type=int,default=42)
    p.add_argument("--output",type=Path,default=Path("waves.ppm"))
    a=p.parse_args()
    ppm(a.output,sample(a.seed))
