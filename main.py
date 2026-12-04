import json,os,sys,time,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode())
 for _ in range(5):
  try:
   with u.urlopen(q) as r:return json.load(r)
  except u.HTTPError as x:return{"_":1}if p=="/move" and x.code==400 else sys.exit(1)
  except u.URLError:time.sleep(.5)
 sys.exit(1)
S=[-1]*128;J=[-1]*128;R=(1,1,-1,-1);F=(-1,1,-1,1)
for i in range(128):
 s,d=divmod(i,4);r=s//4;f=(s%4)*2+r%2
 a,b=r+R[d],f+F[d]
 if 0<=a<8 and 0<=b<8:S[i]=a*4+b//2
 a,b=r+2*R[d],f+2*F[d]
 if 0<=a<8 and 0<=b<8:J[i]=a*4+b//2
PM=[0]*32;PK=[0]*32
for s in range(32):
 r,f=s//4,(s%4)*2+s//4%2
 PM[s]=r*(r+3)//2+(r>6)+4*(2<=f<=5)+2*(1<r<6 and 1<f<6)
 PK[s]=16-abs(2*f-7)-abs(2*r-7)
TT={};H=[0]*2048;N=[0];CAP=[24000];MX=[12]
class X(Exception):pass
def aj(s,p):return s+p if s>99000 else s-p if s<-99000 else s
def gen(B,W,K,y):
 global C,O
 us=B if y==0 else W;th=W if y==0 else B;o=B|W;C=15<<28 if y==0 else 15
 l,h=(0,1) if y==0 else (2,3);O=[];Q=[];x=us
 while x:
  b=x&-x;s=b.bit_length()-1;x^=b;k=K>>s&1;a,c=(0,3) if k else (l,h)
  jm(s,s,k,a,c,o^b,th,0,(s,))
  for d in range(a,c+1):
   t=S[s*4+d]
   if t>=0 and not o>>t&1:Q.append((s,t,0,not k and C>>t&1,(s,t)))
 return O or Q
def jm(a,s,k,l,h,o,th,t,p):
 f=0
 for d in range(l,h+1):
  n=J[s*4+d]
  if n<0 or o>>n&1:continue
  m=S[s*4+d]
  if not th>>m&1:continue
  f=1;v=t|1<<m;q=p+(n,)
  if not k and C>>n&1:O.append((a,n,v,1,q))
  else:jm(a,n,k,l,h,o&~(1<<m),th&~(1<<m),v,q)
 if not f and t:O.append((a,s,t,0,p))
def ap(B,W,K,y,m):
 f,t,c,r,p=m;v=1<<f|1<<t
 if y:W^=v;B&=~c
 else:B^=v;W&=~c
 K&=~c
 if K>>f&1:K^=v
 elif r:K|=1<<t
 return B,W,K
def ev(B,W,K,y):
 a=p=0;m=B
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b;k=K>>s&1;a+=100+40*k;p+=PK[s] if k else PM[s]
 m=W
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b;k=K>>s&1;a-=100+40*k;p-=PK[31-s] if k else PM[31-s]
 n=(B|W).bit_count();v=a+p+a*(24-n)//80
 if n<=6:
  A=K&B;D=K&W
  if A and D:
   s=(A&-A).bit_length()-1;t=(D&-D).bit_length()-1
   v+=(10-abs(s//4-t//4)-abs((s%4)*2+s//4%2-((t%4)*2+t//4%2)))*3*((a>0)-(a<0))
 return v if y==0 else -v
def sr(B,W,K,y,q,d,al,be,pl):
 N[0]+=1
 if N[0]>CAP[0]:raise X
 if q>=40:return 0
 mv=gen(B,W,K,y)
 if not mv:return pl-99900
 if d<=0 and not mv[0][2]:return ev(B,W,K,y)
 e=TT.get(ke:=(B,W,K,y,q));tm=0
 if e and e[0]>=d:
  s=aj(e[1],-pl)
  if e[2]==1:return s
  if e[2]==2 and s>=be:return s
  if e[2]==3 and s<=al:return s
  tm=e[3]
 mv.sort(key=lambda v:-(1<<30 if v==tm else (1<<29)+99*v[2].bit_count() if v[2] else 1<<28 if v[3] else H[y*1024+v[0]*32+v[1]]))
 bs=-10**6;bm=mv[0];a0=al
 for i,v in enumerate(mv):
  B2,W2,K2=ap(B,W,K,y,v);q2=0 if v[2] else q+1
  nd=d-1
  if i>=4 and d>=4 and not v[2] and not v[3]:nd=d-2
  if i==0:s=-sr(B2,W2,K2,y^1,q2,nd,-be,-al,pl+1)
  else:
   s=-sr(B2,W2,K2,y^1,q2,nd,-al-1,-al,pl+1)
   if s>al:s=-sr(B2,W2,K2,y^1,q2,d-1,-be,-al,pl+1)
  if s>bs:bs=s;bm=v
  if s>al:al=s
  if al>=be:H[y*1024+v[0]*32+v[1]]+=d*d;break
 TT[ke]=(d,aj(bs,pl),2 if bs>=be else 3 if bs<=a0 else 1,bm)
 return bs
def ch(B,W,K,y,q,legal):
 mv=gen(B,W,K,y)
 if len(mv)==1:return legal[0]
 n=(B|W).bit_count()
 CAP[0],MX[0]=(32000,30) if n<=4 else (24000,20) if n<=8 else (20000,14) if n<=12 else (16000,12)
 sc={};bm=mv[0];N[0]=0
 for d in range(2,MX[0]+1):
  mv.sort(key=lambda m:-sc.get(m,0));al=-10**9;cb=None;cs=-10**9
  try:
   for v in mv:
    B2,W2,K2=ap(B,W,K,y,v);q2=0 if v[2] else q+1
    s=-sr(B2,W2,K2,y^1,q2,d-1,-10**9,-al,1);sc[v]=s
    if s>cs:cs=s;cb=v
    if s>al:al=s
  except X:break
  if cb:bm=cb
  if cs>99000:break
 return "".join("abcdefgh"[(s%4)*2+s//4%2]+str(s//4+1) for s in bm[4])
def ps(t):
 a,b,q=t.split();B=W=K=0
 for i,x in enumerate(a):
  v=".bBwW".find(x)
  if v:
   if v<3:B|=1<<i
   else:W|=1<<i
   if v%2==0:K|=1<<i
 return B,W,K,0 if b=="b" else 1,int(q)
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"];B,W,K,y,q=ps(p);m=ch(B,W,K,y,q,g["legal_moves"])
  r=P("/move",{"game":g["game"],"move":m})
  g=P("/game",{}) if r.get("_") else r
  if g.get("position")==p:sys.exit(1)
