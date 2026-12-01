import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"].rstrip('/')
L=20000;W=30000;Y=range(32)
def P(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 else-1
F=[i%4*2+i//4%2 for i in Y]
D4=((1,-1),(1,1),(-1,-1),(-1,1))
N=[[P(i//4+x,F[i]+y)for x,y in D4]for i in Y]
J=[[P(i//4+2*x,F[i]+2*y)for x,y in D4]for i in Y]
NM=['abcdefgh'[F[i]]+str(i//4+1)for i in Y]
DI=[[max(abs(i//4-j//4),abs(F[i]-F[j]))for j in Y]for i in Y]
V={q:[0]*32 for q in(1,-1,2,-2)}
A=(8,2,4,7,11,16,22,0)
for i in Y:
 r=i//4;c=(1<F[i]<6)+(1<r<6)
 V[1][i]=100+A[r]+2*c;V[-1][i]=-100-A[7-r]-2*c;V[2][i]=200+5*c;V[-2][i]=-V[2][i]
DP={1:(0,1),-1:(2,3),2:range(4),-2:range(4)}
CR={1:7,-1:0,2:9,-2:9}
M={'.':0,'b':1,'B':2,'w':-1,'W':-2}
T={};H={};K=0
def X(b,i,p,s,m,o):
 f=1
 for d in DP[p]:
  j=J[i][d]
  if j>=0 and b[j]==0 and b[N[i][d]]*s<0:
   c=b[:];c[i]=c[N[i][d]]=0;f=0
   if j//4==CR[p]:c[j]=2*p;o.append((m+(j,),c))
   else:c[j]=p;X(c,j,p,s,m+(j,),o)
 if f and m[1:]:o.append((m,b))
def G(b,s):
 j=[];t=[]
 for i in Y:
  p=b[i]
  if p*s>0:
   X(b,i,p,s,(i,),j)
   if not j:
    for d in DP[p]:
     n=N[i][d]
     if n>=0 and b[n]==0:c=b[:];c[i]=0;c[n]=2*p if n//4==CR[p]else p;t.append(((i,n),c))
 return(j,1)if j else(t,0)
def E(b):
 e=sum([V[p][i]for i,p in enumerate(b)if p]);z=b.count(0);q=sum(b)
 if q:
  g=(q>0)*2-1;e+=g*(z-8)*5
  if z>23:e-=g*sum(DI[i][j]for i in Y if b[i]==2*g for j in Y if b[j]*g<0)
 return e
def S(b,s,d,a,e,p):
 global K
 K+=1
 if K>L:raise EOFError
 m,c=G(b,s)
 if not m:return p-W
 if d<1 and not c:return E(b)*s
 k=(*b,s);t=T.get(k);h=0
 if t:
  u,g,v,h=t
  if abs(v)>W-99:v=v-p if v>0 else v+p
  if u>=d and(g==0 or g>0 and v>=e or g<0 and v<=a):return v
 o=a;w=-2*W;y=0
 m.sort(key=lambda x:(x[0]!=h,-len(x[0]),abs(b[x[0][0]])-abs(x[1][x[0][-1]]),-H.get(x[0],0)))
 for x,n in m:
  v=-S(n,-s,d-1,-e,-a,p+1)
  if v>w:
   w=v;y=x
   if v>a:
    a=v
    if a>=e:H[x]=H.get(x,0)+d*d;break
 T[k]=(d,(w>=e)-(w<=o),w+(p if w>0 else-p)if abs(w)>W-99 else w,y)
 return w
def Z(q,l):
 global K,T,H
 if len(l)<2:return l[0]
 t=[x for x in q if x in M];b=[M[x]for x in t[:32]]
 s=1 if b[NM.index(l[0][:2])]>0 else-1
 T={};H={};K=0
 f=lambda m:''.join(NM[i]for i in m)
 ms=sorted([x for x in G(b,s)[0]if f(x[0])in l],key=lambda x:l.index(f(x[0])))
 if not ms:return l[0]
 bm=ms[0]
 try:
  for D in range(1,64):
   a=-2*W;c=ms[0]
   for x in ms:
    v=-S(x[1],-s,D-1,-2*W,-a,1)
    if v>a:a=v;c=x
   bm=c;ms.remove(c);ms.insert(0,c)
   if abs(a)>W-99:break
 except EOFError:pass
 return f(bm[0])
def C(p,d):return json.load(R.urlopen(R.Request(U+p,json.dumps(d).encode(),{'Content-Type':'application/json'})))
g=C('/game',{})
while 1:
 s=g.get('status')
 if s=='done':break
 if s=='your_move':
  l=g['legal_moves']
  try:m=Z(g['position'],l)
  except Exception:m=l[0]
  if m not in l:m=l[0]
  try:g=C('/move',{'game':g['game'],'move':m})
  except Exception:g=C('/move',{'game':g['game'],'move':l[0]})
 else:g=C('/game',{})
