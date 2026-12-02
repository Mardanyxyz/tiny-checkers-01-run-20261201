import json,os
from urllib.request import*
U=os.environ["MAKEFUN_ENV_URL"]
I=-10**9
BD=0xAA55AA55AA55AA55
AF=0x0101010101010101
HF=0x8080808080808080
V,W=zip(*[(100+s//8*5+m*2,175+m*3)for s in range(64)for m in[min(s%8,7-s%8)]])
T={}
K={}
C=[0]
Z=Exception
def P(p):
 q=p.split();x=[0,0,0,0]
 for i,ch in enumerate(q[0]):
  if ch!='.':
   r=i//4;x['bBwW'.index(ch)]|=1<<(r*8+i%4*2+r%2)
 t=q[1]=='b';n=int(q[2])
 return(x[0],x[1],x[2],x[3],t,n)if t else(x[2],x[3],x[0],x[1],t,n)
def J(p,k,t,a,b,c,d,h,o,u):
 f=0
 for s in((9,7,-7,-9)if k else(9,7)if t else(-7,-9)):
  m=(AF,HF)[s in(9,-7)]
  if p&m:continue
  n=p<<s if s>0 else p>>-s
  if not n&(c|d)or n&m:continue
  l=n<<s if s>0 else n>>-s
  if l&(a|b|c|d)or not l&BD:continue
  f=1;q=l.bit_length()-1;r=not k and((t and q>55)or(not t and q<8))
  x,y,z,w=a,b,c,d
  if n&c:z&=~n
  else:w&=~n
  if k:y=y&~p|l
  elif r:x&=~p;y|=l
  else:x=x&~p|l
  if r:u.append((h[0],q,o|n,1,h+[q]))
  else:J(l,k,t,x,y,z,w,h+[q],o|n,u)
 if not f and o:u.append((h[0],h[-1],o,0,h))
def G(a,b,c,d,t):
 Y=~(a|b|c|d)&BD;o=[];r=0
 for P,S in((a,(9,7)if t else(-7,-9)),(b,(9,7,-7,-9))):
  q=0
  for s in S:
   m=(AF,HF)[s in(9,-7)]
   x=P&~m;x=x<<s if s>0 else x>>-s;x&=c|d;x&=~m;x=x<<s if s>0 else x>>-s;x&=Y
   q|=x>>2*s if s>0 else x<<-2*s
  r|=q&P
 if r:
  while r:
   x=r&-r;r^=x;J(x,bool(x&b),t,a,b,c,d,[x.bit_length()-1],0,o)
  return o
 dm=((a<<9&~AF|a<<7&~HF)if t else(a>>7&~AF|a>>9&~HF))&Y
 dk=(b<<9&~AF|b<<7&~HF|b>>7&~AF|b>>9&~HF)&Y
 while dm:
  x=dm&-dm;dm^=x;q=x.bit_length()-1;w=(t and q>55)or(not t and q<8)
  if t:
   if x>>9&a:o.append((q-9,q,0,w,[q-9,q]))
   if x>>7&a:o.append((q-7,q,0,w,[q-7,q]))
  else:
   if x<<7&a:o.append((q+7,q,0,w,[q+7,q]))
   if x<<9&a:o.append((q+9,q,0,w,[q+9,q]))
 while dk:
  x=dk&-dk;dk^=x;q=x.bit_length()-1
  for s in(9,7,-7,-9):
   y=x>>s if s>0 else x<<-s
   if y&b:
    z=y.bit_length()-1;o.append((z,q,0,0,[z,q]))
 return o
def A(a,b,c,d,m):
 f,g,o,w,_=m;u=1<<f;v=1<<g
 if u&b:b=b&~u|v
 elif w:a&=~u;b|=v
 else:a=a&~u|v
 c&=~o;d&=~o
 return c,d,a,b
def E(a,b,c,d,t):
 s=0
 for p,T2,o in((a,V,0),(b,W,0),(c,V,1),(d,W,1)):
  while p:
   x=p&-p;p^=x;q=x.bit_length()-1;v=T2[63-q]if(o==1)==t else T2[q];s+=v if o==0 else-v
 n=(a|b|c|d).bit_count()
 if n<13:s+=s*(12-n)//16
 if n<7 and b and d and abs(s)>60:
  i=b.bit_length()-1;j=d.bit_length()-1;s+=(14-(abs(i//8-j//8)+abs(i%8-j%8)))*5*(1 if s>0 else-1)
 return s+3
def O(m,v,p):
 k=K.get(p);r=[]
 for x in m:
  s=x[2].bit_count()*1000+500*x[3]
  if v and x[:3]==v[:3]:s+=10**7
  elif k and(x[0],x[1])==k:s+=100
  r.append((-s,x))
 r.sort();return[x for _,x in r]
def S(a,b,c,d,t,e,f,g,h,i):
 C[0]+=1
 if C[0]>13e3:raise Z
 if h>39:return 0
 j=T.get(y:=(a,b,c,d,t));v=None
 if j and j[0]>=e:
  _,q,s,w=j;v=w
  if q==0 or q==1 and s<=f or q==2 and s>=g:return s
 m=G(a,b,c,d,t)
 if not m:return -100000+i
 if e<1:
  p=[x for x in m if x[2]]
  if not p:return(E(a,b,c,d,t)+len(m)*2)*(40-h)//40
  m=p
 m=O(m,v,i);s=I;w=None;u=f
 for n,x in enumerate(m):
  p,q,r,z=A(a,b,c,d,x);H2=0 if x[2]else h+1
  if n==0:sc=-S(p,q,r,z,not t,e-1,-g,-u,H2,i+1)
  else:
   sc=-S(p,q,r,z,not t,e-1,-u-1,-u,H2,i+1)
   if u<sc<g:sc=-S(p,q,r,z,not t,e-1,-g,-u,H2,i+1)
  if sc>s:
   s=sc;w=x
   if sc>u:
    u=sc
    if u>=g:break
 if w and not w[2]:K[i]=(w[0],w[1])
 if len(T)>5e5:T.clear()
 T[y]=(e,(s>=g)*2+(s<=f),s,w)
 return s
def B(a,b,c,d,t,h):
 m=G(a,b,c,d,t)
 if not m:return None
 if len(m)==1:return m[0]
 C[0]=0;z=m[0];m=O(m,None,0)
 for e in range(1,17):
  try:
   y=None;v=u=I
   for x in m:
    p,q,r,s2=A(a,b,c,d,x)
    sc=-S(p,q,r,s2,not t,e-1,I,-u,0 if x[2]else h+1,1)
    if sc>v:v=sc;y=x
    if sc>u:u=sc
   z=y
   if v>99950:break
   m.remove(z);m.insert(0,z)
  except Z:break
 return z
def R(p,b):
 q=Request(U+p,json.dumps(b).encode())
 try:
  with urlopen(q)as r:return json.load(r)
 except:raise
while True:
 g=R("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  m=B(*P(g["position"]));L=g["legal_moves"];s=''.join("abcdefgh"[x&7]+str(x//8+1)for x in m[4])if m else L[0]
  if s not in L:s=L[0]
  g=R("/move",{"game":g["game"],"move":s})