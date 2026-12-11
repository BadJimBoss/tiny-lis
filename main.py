import glob,bisect
p=glob.glob('/input/*')[0]
a=map(int,open(p).read().split())
f=open('/output/'+p[7:-3]+'.out','w')
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):x=next(a);d[(j:=bisect.bisect_left(d,x)):j+1]=[x]
 print(len(d),file=f)