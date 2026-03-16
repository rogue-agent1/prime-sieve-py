import random
def sieve(n):
    if n<2: return[]
    s=[True]*(n+1);s[0]=s[1]=False
    for i in range(2,int(n**0.5)+1):
        if s[i]:
            for j in range(i*i,n+1,i): s[j]=False
    return[i for i,v in enumerate(s) if v]

def miller_rabin(n,k=10):
    if n<2: return False
    if n<4: return True
    if n%2==0: return False
    d=n-1;r=0
    while d%2==0: d//=2;r+=1
    for _ in range(k):
        a=random.randrange(2,n-1);x=pow(a,d,n)
        if x==1 or x==n-1: continue
        for _ in range(r-1):
            x=pow(x,2,n)
            if x==n-1: break
        else: return False
    return True

def factorize(n):
    factors=[]
    for p in[2,3,5,7,11,13]:
        while n%p==0: factors.append(p);n//=p
    d=17
    while d*d<=n:
        while n%d==0: factors.append(d);n//=d
        d+=2
    if n>1: factors.append(n)
    return factors

def demo():
    p=sieve(100);print(f"Primes<100: {len(p)} -> {p[:10]}...")
    print(f"Is 104729 prime? {miller_rabin(104729)}")
    print(f"Factorize 360360: {factorize(360360)}")
if __name__=="__main__": demo()
