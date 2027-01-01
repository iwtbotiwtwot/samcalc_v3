#include <stdint.h>
#include <stddef.h>
// Python checks that all partial sums fit int64 before entry.
void sam_conv(const int32_t *a,size_t m,const int32_t *b,size_t n,int64_t *restrict z){
    for(size_t i=0;i<m;i++)
        for(size_t j=0;j<n;j++) z[i+j]+=(int64_t)a[i]*b[j];
}
#include <stdlib.h>
#include <string.h>
static uint32_t power43(uint64_t a,uint32_t n,uint32_t p){
    uint64_t r=1;
    while(n){ if(n&1)r=r*a%p; a=a*a%p; n>>=1; }
    return r;
}
static inline __attribute__((always_inline)) void transform43(uint32_t *a,size_t n,uint32_t p,int inv){
    for(size_t i=1,j=0;i<n;i++){
        size_t t=n>>1;
        while(j&t){j^=t;t>>=1;}
        j|=t;
        if(i<j){uint32_t u=a[i];a[i]=a[j];a[j]=u;}
    }
    for(size_t l=2;l<=n;l*=2){
        uint32_t w=power43(3,(p-1)/l,p);
        if(inv)w=power43(w,p-2,p);
        for(size_t i=0;i<n;i+=l){
            uint64_t r=1;
            for(size_t j=i;j<i+l/2;j++){
                uint32_t x=a[j],y=a[j+l/2]*r%p;
                a[j]=x+y>=p?x+y-p:x+y;
                a[j+l/2]=x>=y?x-y:x+p-y;
                r=r*w%p;
            }
        }
    }
    if(inv){
        uint64_t k=power43(n,p-2,p);
        for(size_t i=0;i<n;i++)a[i]=a[i]*k%p;
    }
}
// Two modular transforms, centered reconstruction. Caller bounds absolute sums.
int sam_ntt(const int32_t *a,size_t m,const int32_t *b,size_t n,int64_t *z){
    if(!m||!n||m>(1u<<21)||n>(1u<<21)||m+n-1>(1u<<21))return -1;
    size_t len=m+n-1,s=1;
    while(s<len)s*=2;
    uint32_t *x=malloc(2*s*sizeof(*x));
    if(!x)return -2;
    uint32_t *y=x+s;
    const uint64_t P=998244353,Q=1004535809;
    uint64_t k=power43(P,Q-2,Q);
    #pragma GCC unroll 2
    for(int pass=0;pass<2;pass++){
        uint32_t p=pass?Q:P;
        memset(x,0,2*s*sizeof(*x));
        for(size_t i=0;i<m;i++)x[i]=((int64_t)a[i]+3LL*p)%p;
        for(size_t i=0;i<n;i++)y[i]=((int64_t)b[i]+3LL*p)%p;
        transform43(x,s,p,0);transform43(y,s,p,0);
        for(size_t i=0;i<s;i++)x[i]=(uint64_t)x[i]*y[i]%p;
        transform43(x,s,p,1);
        for(size_t i=0;i<len;i++){
            if(!pass)z[i]=x[i];
            else {
                uint64_t t=z[i]+P*((x[i]+Q-z[i])*k%Q);
                z[i]=(int64_t)t-(t>P*Q/2?(int64_t)(P*Q):0);
            }
        }
    }
    free(x);return 0;
}
// 16-bit limbs give at most 2^20 * 65535^2 per coefficient.
int sam_product(const unsigned char *a,size_t m,const unsigned char *b,size_t n,unsigned char *out){
    if(!m||!n||m>(1u<<22)||n>(1u<<22))return -1;
    size_t u=(m+1)/2,v=(n+1)/2;
    if(u+v-1>(1u<<21))return -1;
    int32_t *x=malloc((u+v)*sizeof(*x));
    int64_t *z=malloc((u+v)*sizeof(*z));
    if(!x||!z){free(x);free(z);return -2;}
    for(size_t i=0;i<u;i++)x[i]=a[2*i]+(2*i+1<m?256*a[2*i+1]:0);
    for(size_t i=0;i<v;i++)x[u+i]=b[2*i]+(2*i+1<n?256*b[2*i+1]:0);
    int err=sam_ntt(x,u,x+u,v,z);
    free(x);
    if(!err){
        int64_t carry=0;z[u+v-1]=0;
        for(size_t i=0;i<u+v;i++){
            carry+=z[i];
            if(2*i<m+n)out[2*i]=carry&255;
            if(2*i+1<m+n)out[2*i+1]=(carry>>8)&255;
            carry>>=16;
        }
    }
    free(z);return err;
}
