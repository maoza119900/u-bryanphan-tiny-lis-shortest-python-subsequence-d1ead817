from bisect import*
import glob
f=glob.glob('/input/*')[0]
i=map(int,open(f).read().split())
o=open(f'/output/{f[7:-3]}.out','w')
for _ in[0]*next(i):
 d=[]
 for _ in[0]*next(i):v=next(i);d[(j:=bisect_left(d,v)):j+1]=v,
 print(len(d),file=o)
