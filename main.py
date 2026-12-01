import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
def P(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={"Content-Type":"application/json"})
 with u.urlopen(r) as x:return json.load(x)
R=[i//4 for i in range(32)];F=[(i%4)*2+R[i]%2 for i in range(32)]
N=[[-1]*4 for _ in range(32)];L=[[-1]*4 for _ in range(32)]
for i in range(32):
 for d,(a,f) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r=R[i]+a;g=F[i]+f
  if 0<=r<8 and 0<=g<8:
   N[i][d]=r*4+(g-r%2)//2;r+=a;g+=f
   if 0<=r<8 and 0<=g<8:L[i][d]=r*4+(g-r%2)//2
K=200;B=24000;T={};Y=[[0,0] for _ in range(40)];C=[0]
def D(s,p):return range(4) if p%2==0 else range(2*s,2*s+2)
def J(b,s,c,p,t,o):
 f=0;v=b[c]
 for d in D(s,v):
  n=N[c][d];l=L[c][d]
  if n>=0 and l>=0 and not b[l] and b[n] and (b[n]-1)//2!=s:
   q=b[n];b[n]=0;b[c]=0;b[l]=v
   if v%2 and R[l]==7-7*s:o.append((p+(l,),t+(n,)))
   elif J(b,s,l,p+(l,),t+(n,),o):pass
   else:o.append((p+(l,),t+(n,)))
   b[l]=0;b[c]=v;b[n]=q;f=1
 return f
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:J(b,s,i,(i,),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p and (p-1)//2==s:
   for d in D(s,p):
    n=N[i][d]
    if n>=0 and not b[n]:o.append(((i,n),()))
 return o
def A(b,m,s):
 a=m[0];p=b[a[0]];b[a[0]]=0;v=tuple(b[t] for t in m[1])
 for t in m[1]:b[t]=0
 e=a[-1];b[e]=p+1 if p%2 and R[e]==7-7*s else p
 return p,v
def Z(b,m,s,p,v):
 a=m[0];b[a[-1]]=0;b[a[0]]=p
 for t,w in zip(m[1],v):b[t]=w
def E(b):
 t=0;mb=0;mw=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=R[i]
   if p==1:t+=100+6*r+(6 if r==0 else 0)+(3 if 2<r<5 else 0);mb+=100
   elif p==2:t+=K+(4 if 2<r<5 else 0);mb+=K
   elif p==3:t-=100+6*(7-r)+(6 if r==7 else 0)+(3 if 2<r<5 else 0);mw+=100
   else:t-=K+(4 if 2<r<5 else 0);mw+=K
 d=mb-mw
 if d:t+=(24-n)*2 if d>0 else -(24-n)*2
 return t
class X(Exception):pass
def O(b,m,y,t):
 m.sort(key=lambda x:(9999 if x==t else 0)+(500 if x in Y[y] else 0)+150*len(x[1]),reverse=True)
def Q(b,s,d,y,a,e,c):
 if c>39:return 0
 C[0]+=1
 if C[0]>B:raise X
 m=G(b,s)
 if not m:return -100000+y
 x=[q for q in m if q[1]]
 if not x or d<=0:
  v=E(b);return v if s==0 else -v
 v=-10**9
 for q in x:
  p,r=A(b,q,s);v2=-Q(b,1-s,d-1,y+1,-e,-a,0);Z(b,q,s,p,r)
  if v2>v:v=v2
  if v2>a:a=v2
  if a>=e:break
 return v
def S(b,s,d,y,a,e,c):
 if c>39:return 0
 C[0]+=1
 if C[0]>B:raise X
 if d<=0:return Q(b,s,10,y,a,e,c)
 k=bytes(b)+bytes((s,c));h=T.get(k)
 if h and h[0]>=d:
  if h[1]==0:return h[2]
  if h[1]==1 and h[2]>=e:return h[2]
  if h[1]==2 and h[2]<=a:return h[2]
 m=G(b,s)
 if not m:return -100000+y
 O(b,m,y,h[3] if h else 0)
 v=-10**9;w=0;z=a
 for q in m:
  p,r=A(b,q,s);v2=-S(b,1-s,d-1,y+1,-e,-a,0 if q[1] else c+1);Z(b,q,s,p,r)
  if v2>v:v=v2;w=q
  if v2>a:a=v2
  if a>=e:
   if not q[1] and q!=Y[y][0]:Y[y][1]=Y[y][0];Y[y][0]=q
   break
 T[k]=(d,0 if z<v<e else 1 if v>=e else 2,v,w)
 return v
def H(pos,legal):
 f=pos.split();s=0 if f[1]=="b" else 1;c=int(f[2]);b=[0]*32
 M={".":0,"b":1,"B":2,"w":3,"W":4}
 for i,ch in enumerate(f[0]):b[i]=M[ch]
 def sq(t):return (int(t[1])-1)*4+(ord(t[0])-97-(int(t[1])-1)%2)//2
 rms=[]
 for mv in legal:
  p=tuple(sq(mv[i:i+2]) for i in range(0,len(mv),2));t=[]
  for a,z in zip(p,p[1:]):
   if abs(R[a]-R[z])==2:
    r=(R[a]+R[z])//2;g=(F[a]+F[z])//2;t.append(r*4+(g-r%2)//2)
  rms.append((p,tuple(t)))
 if len(rms)==1:return legal[0]
 best=rms[0];C[0]=0
 for d in range(1,13):
  try:
   rms.sort(key=lambda x:x==best,reverse=True)
   bs=-10**9;bb=best
   for mv in rms:
    p,r=A(b,mv,s);v=-S(b,1-s,d-1,1,-10**9,10**9,0 if mv[1] else c+1);Z(b,mv,s,p,r)
    if v>bs:bs=v;bb=mv
   best=bb
  except X:break
 return "".join(chr(97+F[i])+str(R[i]+1) for i in best[0])
lg=0
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 if g["game"]!=lg:T.clear();lg=g["game"]
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":H(g["position"],g["legal_moves"])})
 print(g["game"],g.get("outcome"),file=sys.stderr)
print(g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
