"""Arithmetic checks for the proof of A4(11,8) <= 57. No code or solver library.
The proof of the rank and covering lemmas is mathematical. This program
independently checks the numerical bounds and all 75,582 column profiles.
"""
from itertools import combinations_with_replacement, product
from math import comb
from collections import Counter
from functools import lru_cache

def partitions(n,upper):
    return [p for p in combinations_with_replacement(range(upper+1),4) if sum(p)==n]
def agree(p):
    return sum(a*(a-1)//2 for a in p)
@lru_cache(None)
def least(s,t=0):
    # t cells must be full. An impossible split is assigned a penalty
    # greater than the entire available budget.
    return min((agree(p)for p in partitions(s,4)if p.count(4)>=t),default=1000)
def loss(s):
    return s*(s-1)-10*least(s)

def main():
    if not __debug__:raise ValueError("use ordinary Python, with assertions enabled")
    assert min(map(agree,partitions(17,17)))==28 and 17*16<280
    assert [loss(s)for s in range(10,17)]==[10,10,12,6,2,0,0]
    P=partitions(58,16)
    assert len(P)==9
    pars=[]
    for p in P:
        L=sum(map(loss,p))
        t=p.count(16)
        exceptional=tuple(p)==(13,13,16,16)
        assert (L<=6 if not t else L<=8 or exceptional or min(p)<=12)
        assert L<=14
        for h in p:
            if h<=12:assert least(h,1)>=least(h)+1
            if h==13:assert least(h,2)>=least(h)+1
        pars.append((t,L,exceptional,min(p)))
        print(p,'blocks of size 16',t,'maximum loss',L)
    tab=[[[s*(s-1),[least(s,i)for i in range(4)]] for s in p]for p in P]
    freq=Counter()
    maxloss=[-1]*12
    # Each column of multiplicity h occurs once in the selected 11 positions.
    for A in combinations_with_replacement(range(len(P)),11):
        C=Counter(A)
        z=[0]*4
        for j,h in C.items():z[pars[j][0]]+=h
        k=11-z[0]
        t=z[2]+z[3]
        L=0
        for j,h in C.items():
            full,raw,exceptional,mn=pars[j]
            col=sum(B+pen[full]-sum(x*y for x,y in zip(pen,z))for B,pen in tab[j])
            if mn<=12:assert col<=raw-(k-1)
            if exceptional:assert col<=12-2*(t-1)
            L+=col*h
        freq[k]+=1
        maxloss[k]=max(maxloss[k],L)
        assert L<=(66 if k==0 else 98 if k<=4 else 96)
    assert sum(freq.values())==comb(19,11)==75582
    print('max twice the number of irregular pairs, by number of columns with a full block')
    print(maxloss)
    assert 58-34==24 and 16+49-42<24
    for edges in range(2,34):
        assert (edges+1)//2*3<=2*edges
    for rad in range(18):
        miniso=72-2*33+6*rad
        maxiso=min(29,(3**rad-1)//2)
        assert miniso>maxiso
        if rad<=4:print('radical dimension',rad,'lower',miniso,'upper',maxiso)
    # Gram block of an isolated edge over F3.
    for g,sgn in [(1,1),(2,-1)]:
        assert (11+g*sgn)%3==0 and (g+11*sgn)%3==0
    # The ambient subspace contains the 33 independent contrasts and
    # the constant vector. Both block size and number of blocks are units.
    assert (11*4)%3!=0
    print('PASSED. The arithmetic in the 58-word contradiction is consistent.')
if __name__=='__main__':main()
