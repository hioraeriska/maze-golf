import os
f=os.listdir('/input')[0]
a=open('/input/'+f).read().split()
o=open('/output/'+f[:-2]+'out','w')
i=1
for _ in[0]*int(a[0]):
 R,C=map(int,a[i:i+2]);C+=1;i+=2
 g='#'*C+'#'.join(a[i:i+R])+'#'*C;i+=R
 q=v={g.index('S')};d=0;e=g.index('E')
 while q and e not in q:
  q={n for p in q for x in(1,-1,C,-C)if g[n:=p+x]!='#'}-v;v|=q;d+=1
 print(d if q else-1,file=o)
