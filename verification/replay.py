"""Independent diagnostic: explicitly evaluate all cuts, all labelled graphs n=4..6."""
from fractions import Fraction
from itertools import combinations

def bound(n,m):
    k=n//2+1
    return k*(m-k)-Fraction(m,4)*(n-2+Fraction(2*m,n-1))

for n in range(6,1001):
    N=n*(n-1)//2
    L,R=(Fraction(n*n-5*n-4,4*(n-1)),Fraction((n-4)*(2*n+1),4)) if n%2==0 else (Fraction((n+1)*(n-5),4*(n-1)),Fraction(n*n-4*n-1,4))
    assert bound(n,n+1)==L>0 and bound(n,N)==R>0
assert bound(5,7)==Fraction(5,8) and bound(5,10)==1

for n in (4,5,6):
    pairs=list(combinations(range(n),2))
    N=len(pairs)
    cuts=[]
    for side in range(1,1<<(n-1)):
        maskA=maskB=0
        for j,(u,v) in enumerate(pairs):
            uv=((side>>u)&1)+((side>>v)&1)
            maskA|=(uv==2)<<j
            maskB|=(uv==0)<<j
        cuts.append((maskA,maskB))
    k=n//2+1
    hist=[0]*(k+1)
    for G in range(1<<N):
        m=G.bit_count()
        best=k+1
        for ma,mb in cuts:
            a=(G&ma).bit_count()
            b=(G&mb).bit_count()
            c=m-a-b
            # A beneficial edit never deletes an internal edge or adds a cut edge.
            for da in range(min(best-1,ma.bit_count()-a)+1):
                for db in range(min(best-1-da,mb.bit_count()-b)+1):
                    for dc in range(min(best-1-da-db,c)+1):
                        if 4*(a+da)*(b+db)>(c-dc)**2:
                            best=min(best,da+db+dc)
                            break
            if best==0:break
        assert best<=k
        hist[best]+=1
    print(n,hist)
