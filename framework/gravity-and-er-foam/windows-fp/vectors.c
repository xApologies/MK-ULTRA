// Portable scalar evaluation of the NumPy 2.3.5 high accuracy vector polynomials
// for positive normal arguments to log and moderate arguments to exp.
// The tables come from NumPy, no study data in this arithmetic implementation.
// Round the reciprocal directly to five fractional bits instead of using
// an architecture-specific 14-bit estimate. This is a portability comparison.
#include "tables.h"
typedef union {unsigned long long u; double d;} Bits;
#define fma __builtin_fma
static double positive_log(double x){
 Bits t={.d=x};
 int k=(t.u>>52)-1023;
 t.u=(t.u & ((1ull<<52)-1))|(1023ull<<52);
 double m=t.d;
 int j=(int)__builtin_nearbyint(32./m);
 double c=j/32.;
 int i=j&15;
 double r=fma(c,m,-1.);
 if (c<0.75) ++k;
 double q=r*r;
 double hi=fma(k,L[112],L[i]);
 double a=hi+r;
 double lo=r-(a-hi);
 double p=fma(q,fma(r,L[48],L[56]),fma(r,L[64],L[72]));
 double w=fma(q,fma(r,L[80],L[88]),fma(r,L[96],L[104]));
 double z=fma(q,fma(q*q,p,w),lo);
 return a+(fma(k,L[120],L[i+16])+z);
}
static double moderate_exp(double x){
 double n=__builtin_floor(16*(x*E[32]));
 int i=(int)n & 15;
 double y=n/16.;
 double r=fma(-y,E[56],fma(-y,E[48],x));
 double q=r*r;
 double p=fma(q,fma(r,E[72],E[80]),fma(r,E[88],E[96]));
 double w=fma(q,p,fma(r,E[104],E[112]));
 double u=fma(r,w,E[16+i]);
 Bits scale={.u=(unsigned long long)(1023+(int)__builtin_floor(y))<<52};
 return scale.d*fma(E[i],u,E[i]);
}
__declspec(dllexport) void vector_eval(int k, const double *x, double *z, int n) {
 for(int i=0;i<n;i++)z[i]=k?moderate_exp(x[i]):positive_log(x[i]);
}
