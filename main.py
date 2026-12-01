import os,json,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL","")
NB=20000
MT=30000
INF=10**9
nodes=0
TT={}
K1=[-1]*64;K2=[-1]*64;H={}
class AB(Exception):pass
def sq(i):
 r,k=i//4,i%4
 return chr(97+2*k+(r&1))+str(r+1)
def RC(i):
 return i//4,2*(i%4)+(i//4&1)
P=[]
for i in range(32):
 r,f=RC(i)
 P.append(r*6+(8 if r==0 else 0)+(3 if 2<=f<=5 else 0))
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:jr(b,i,p,s,[i],[],c)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   r,f=RC(i)
   for d in([s]if abs(p)==1 else(1,-1)):
    for e in(-1,1):
     r2,f2=r+d,f+e
     if 0<=r2<8 and 0<=f2<8 and(r2+f2)%2==0:
      t=r2*4+f2//2
      if b[t]==0:o.append(([i,t],()))
 return o
def jr(b,i,p,s,path,caps,out):
 r,f=RC(i);fd=False
 for d in([s]if abs(p)==1 else(1,-1)):
  for e in(-1,1):
   r2,f2=r+2*d,f+2*e
   if 0<=r2<8 and 0<=f2<8 and(r2+f2)%2==0:
    j=(r+d)*4+(f+e)//2;t=r2*4+f2//2
    if b[j]*s<0 and b[t]==0:
     fd=True;q=b[j];b[j]=0;b[i]=0
     cr=abs(p)==1 and((s==1 and r2==7)or(s==-1 and r2==0))
     b[t]=2*s if cr else p
     if cr:out.append((path+[t],tuple(caps+[j])))
     else:jr(b,t,b[t],s,path+[t],caps+[j],out)
     b[t]=0;b[j]=q;b[i]=p
 if not fd and len(path)>1:out.append((path,tuple(caps)))
def ev(b,s):
 t=0;n=0;A=[];B=[]
 for i,p in enumerate(b):
  if p:
   n+=1
   if p==1:t+=100+P[i]
   elif p==2:t+=200;A+=[i]
   elif p==-1:t-=100+P[31-i]
   else:t-=200;B+=[i]
 if t and n<=10:
  g=1 if t>0 else-1;t+=g*(32-n)*3
  for i in(A if g>0 else B):
   for j in(B if g>0 else A):
    r,f=RC(i);u,v=RC(j);t-=g*max(abs(r-u),abs(f-v))
 return s*t
def ap(b,m):
 c=b[:];p=c[m[0][0]];c[m[0][0]]=0
 for j in m[1]:c[j]=0
 t=m[0][-1];r=t//4
 if abs(p)==1 and((p==1 and r==7)or(p==-1 and r==0)):p=2 if p>0 else-2
 c[t]=p
 return c
def od(ms,b,tm=None,ply=0):
 def k(m):
  v=0
  if tm is not None and m[0]==tm[0]:v+=10000
  for j in m[1]:v+=abs(b[j])*10
  t=m[0][-1];r=t//4;p=b[m[0][0]]
  if abs(p)==1 and((p==1 and r==7)or(p==-1 and r==0)):v+=500
  q=m[0][0]*32+t
  if ply<64 and(q==K1[ply] or q==K2[ply]):v+=800
  v+=H.get(q,0)
  return -v
 return sorted(ms,key=k)
def S(b,s,d,a,be,ply):
 global nodes
 nodes+=1
 if nodes>NB:raise AB
 ms=gen(b,s)
 if not ms:return -MT+ply
 if d<=0:return Q(b,s,a,be,ply,ms)
 k=(tuple(b),s);e=TT.get(k);tm=None
 if e:
  tm=e[3]
  if e[0]>=d:
   v=e[2]
   if v>MT-500:v-=ply
   elif v<-MT+500:v+=ply
   if e[1]==0:return v
   if e[1]==1 and v>=be:return v
   if e[1]==2 and v<=a:return v
 bv=-INF;fl=2;bm=None
 for m in od(ms,b,tm,ply):
  sc=-S(ap(b,m),-s,d-1,-be,-a,ply+1)
  if sc>bv:bv=sc;bm=m
  if sc>a:a=sc;fl=0
  if a>=be:
   fl=1
   if not m[1]:
    q=m[0][0]*32+m[0][-1]
    if ply<64 and q!=K1[ply]:K2[ply]=K1[ply];K1[ply]=q
    H[q]=min(H.get(q,0)+d*d,2000)
   break
 vs=bv
 if vs>MT-500:vs+=ply
 elif vs<-MT+500:vs-=ply
 TT[k]=(d,fl,vs,bm)
 return bv
def Q(b,s,a,be,ply,ms):
 global nodes
 nodes+=1
 if nodes>NB:raise AB
 if not ms:return -MT+ply
 st=ev(b,s) if not ms[0][1] else -INF
 if st>=be:return be
 if st>a:a=st
 for m in ms:
  if not m[1]:continue
  ch=ap(b,m)
  sc=-Q(ch,-s,-be,-a,ply+1,gen(ch,-s))
  if sc>a:a=sc
  if a>=be:return be
 return a
def best(b,s):
 global nodes,TT
 nodes=0;TT={};K1[:]=[-1]*64;K2[:]=[-1]*64;H.clear()
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 bm=ms[0];d=1
 while True:
  nb=bm;bv=-INF;a=-INF
  try:
   for m in od(ms,b,bm):
    sc=-S(ap(b,m),-s,d-1,-INF,-a,1)
    if sc>bv:bv=sc;nb=m
    if sc>a:a=sc
  except AB:break
  bm=nb;d+=1
  if nodes>=NB:break
 return bm
def post(p,o):
 q=urllib.request.Request(U+p,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 with urllib.request.urlopen(q,timeout=9) as r:return json.load(r)
def main():
 while True:
  g=post("/game",{})
  if g.get("status")=="done":return
  while g.get("status")=="your_move":
   z=g["position"].split()
   b=[0]*32;mp={".":0,"b":1,"B":2,"w":-1,"W":-2}
   for i,ch in enumerate(z[0]):b[i]=mp[ch]
   s=1 if z[1]=="b" else-1
   ms=gen(b,s)
   mv=ms[0] if len(ms)==1 else best(b,s)
   g=post("/move",{"game":g["game"],"move":"".join(sq(i)for i in mv[0])})
if __name__=="__main__":main()
