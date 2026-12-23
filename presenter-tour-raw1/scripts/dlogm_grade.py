# Approximate D-Log M -> Rec.709 display grade (NOT the official DJI LUT): monotone tone curve + luma-preserving saturation.
import numpy as np
from scipy.interpolate import PchipInterpolator
X=[0,0.10,0.20,0.38,0.55,0.72,0.82,1.0]
Y=[0,0.055,0.155,0.42,0.655,0.875,0.965,1.0]
CURVE=PchipInterpolator(X,Y)
LUT=np.clip(CURVE(np.linspace(0,1,4096)),0,1).astype(np.float32)
def grade(rgb,sat=1.32,warm=0.012):
    """rgb float32 0..1 (H,W,3) -> graded float32 0..1"""
    i=np.clip((rgb*4095).astype(np.int32),0,4095); o=LUT[i]
    y=(o*np.array([0.2126,0.7152,0.0722],np.float32)).sum(-1,keepdims=True)
    o=y+(o-y)*sat
    o[...,0]+=warm; o[...,2]-=warm
    return np.clip(o,0,1)
