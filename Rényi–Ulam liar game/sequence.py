"""A325908. Ordered threshold search with at most one lie. Python 3."""
from functools import lru_cache

def last(lo,hi,test):
    # lo is feasible, hi is an inclusive upper bound.
    # Try a split near the observed overhead, but verify both sides.
    while lo<hi:
        m=(lo+hi+1)//2
        if test(m):lo=m
        else:hi=m-1
    return lo

def search(lo,hi,hint,test):
    if lo==hi:return lo
    p=min(hi,max(lo+1,hint))
    d=1
    if test(p):
        lo=p
        while lo<hi:
            t=min(hi,p+d)
            if not test(t):
                hi=t-1
                break
            lo=t
            d*=2
    else:
        hi=p-1
        while lo<hi:
            t=max(lo,p-d)
            if test(t):
                lo=t
                break
            hi=t-1
            d*=2
    return last(lo,hi,test)

def sequence(depth=30):
    cap=[1]

    @lru_cache(maxsize=500000)
    def G(r,a,n):
        """2^r minus maximum trailing spent count, or >2^r if impossible."""
        if not n or not r:return a+n
        h=1<<(r-1)
        if n>cap[r] or a+(r+1)*n>2*h:return 2*h+1
        if a+n>=h:return h+G(r-1,a+n-h,n)
        w=G(r-1,a,n)
        if w<=h:return w+n
        high=min(n-1,cap[r-1],(h-a-n)//(r-1))
        hint=(h-a-n)*1000//(1000*(r-1)+2339)
        i=search(0,high,hint,lambda j:G(r-1,a,j)+n-j<=h)
        return h+G(r-1,i,n-i)

    for r in range(1,depth+1):
        h=1<<(r-1)
        hint=2*h*1000//(1000*(r+1)+2339)
        def ok(n):
            return G(r-1,0,(n+1)//2)+n//2<=h
        cap.append(search(cap[-1],2*h//(r+1),hint,ok))
    return cap

if __name__=='__main__':
    for i,n in enumerate(sequence()):print(i,n)
