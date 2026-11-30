import json,os,math
from statistics import median as M
def Z(t,v):
 y=[*map(math.log10,v)]
 w=sorted(y);c=-9
 while w[1:]:
  g,j=max((w[i+1]-w[i],i)for i in range(len(w)-1))
  if g<.1 or w[j//2]>-.8:break
  c,*w=w[j:]
 a,b=zip(*filter(lambda p:p[1]>c,zip(t,y)))
 m=len(a)
 if m<15 or a[-1]-a[0]<14:return"insufficient_data",None
 j=M(b);p=b.index(max(b))
 if b[p]>j+.25:
  s=e=p
  while s and b[s-1]>j+.1:s-=1
  while e<m-1 and b[e+1]>j+.1:e+=1
  if e>s+2 and b[-1]<j+.12:return"spike_recovery",a[s]
 k=max(range(6,m-6),key=lambda j:abs(sum(b[:j])*m-sum(b)*j))
 if M(b[k:])-M(b[:k])>.06:
  jj=k-1
  while jj and b[jj]>M(b[:k])+.04:jj-=1
  return("sustained_rise"if b[-1]-M(b[k:k+8])>.08 else"step_stable"),a[jj]
 return"no_change",None
G=os.getenv;i=G("MAKEFUN_INPUT_DIR","/input");o=G("MAKEFUN_OUTPUT_DIR","/output")
for f in os.listdir(i):
 t,v=json.load(open(i+"/"+f)).values()
 a,b=Z(t,v)
 json.dump({"label":a,"onset_time":b},open(o+"/"+f[:-2]+"out","w"))
