"""Optional binary64 vector math provider for isolated diagnostics.
For native contiguous float64 array arguments in well-conditioned real ranges.
Delegate all other cases, scalars and explicit ufunc options to stock NumPy.
No knowledge of studies, input names, expected values or reference tables.
"""
from pathlib import Path
import ctypes, hashlib
import numpy as np
library=Path(__file__).resolve().with_name('vectors.dll')
f=ctypes.CDLL(str(library)).vector_eval
f.argtypes=[ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int]
f.restype=None
original=(np.log,np.exp)
class Dispatcher:
 def __init__(self,k):self.index=k
 def __getattr__(self,attr):return getattr(original[self.index],attr)
 def __call__(self,x,*args,**kwargs):
  if not args and not kwargs and type(x) is np.ndarray and x.dtype==np.float64 and x.ndim and 0 < x.size < 2**31:
   lo,hi=np.min(x),np.max(x)
   if (self.index==0 and lo>=np.finfo(float).tiny and np.isfinite(hi)) or (self.index==1 and lo>=-700 and hi<=700):
    a=np.ascontiguousarray(x)
    z=np.empty_like(a)
    f(self.index,a.ctypes.data,z.ctypes.data,z.size)
    return z
  return original[self.index](x,*args,**kwargs)
def enable():
 np.log,np.exp=Dispatcher(0),Dispatcher(1)
if __name__=="__main__":
 import runpy,sys
 enable()
 sys.argv=sys.argv[1:]
 runpy.run_path(sys.argv[0],run_name="__main__")
