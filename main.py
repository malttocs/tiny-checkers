import json,os,sys,urllib.request as r,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
A=[-1]*128;B=[-1]*128
for s in range(32):
 q=s//4;f=(s%4)*2+q%2
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=q+a;y=f+b
  if 0<=x<8 and 0<=y<8:A[s*4+d]=x*4+(y>>1)
  x=q+2*a;y=f+2*b
  if 0<=x<8 and 0<=y<8:B[s*4+d]=x*4+(y>>1)
V=[0,0,2,4,7,11,16,0]
X=[0]*32;Y=[0]*32
for s in range(32):
 q=s//4;f=(s%4)*2+q%2;v=V[q]
 if 2<=q<=5 and 2<=f<=5:v+=3
 if f==0 or f==7:v-=1
 if q==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 X[s]=v;Y[s]=3*(min(f,7-f)+min(q,7-q))-6
Z=100000;T={};N=0;L=0;W=False
def Q(n):return (int(n[1])-1)*4+((ord(n[0])-97)>>1)
def D(a,s,k,c,t,o,p,u):
 d=range(4) if k else range(2) if c==0 else range(2,4);j=False
 for x in d:
  m=A[s*4+x]
  if m<0 or not (t>>m)&1:continue
  l=B[s*4+x]
  if l<0 or (o>>l)&1:continue
  j=True;n2=p|(1<<m)
  if not k and (l>=28 if c==0 else l<4):u.append((a,l,n2,True))
  else:D(a,l,k,c,t&~(1<<m),o&~(1<<m),n2,u)
 if not j and p:u.append((a,s,p,False))
def G(b,w,k,c):
 u=b if c==0 else w;t=w if c==0 else b;o=b|w;v=[]
 m=u
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;D(s,s,(k>>s)&1,c,t,o^(1<<s),0,v)
 if v:return v
 m=u
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;g=(k>>s)&1
  d=range(4) if g else range(2) if c==0 else range(2,4)
  for x in d:
   t2=A[s*4+x]
   if t2>=0 and not (o>>t2)&1:v.append((s,t2,0,(t2>=28 if c==0 else t2<4)))
 return v
def E(b,w,k):
 a=0;p=0;m=b
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l
  if (k>>s)&1:a+=300;p+=Y[s]
  else:a+=100;p+=X[s]
 m=w
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l
  if (k>>s)&1:a-=300;p-=Y[31-s]
  else:a-=100;p-=X[31-s]
 return a+p+a*(24-(b|w).bit_count())//96
def M(b,w,k,c,f,t,p,z):
 g=(k>>f)&1
 if c==0:b=(b^(1<<f))|(1<<t);w&=~p
 else:w=(w^(1<<f))|(1<<t);b&=~p
 k&=~(1<<f)&~p
 if g or z:k|=(1<<t)
 return b,w,k
def S(b,w,k,c,q,d,a,y,pl):
 global N,W
 N+=1
 if N>=L:W=True;return 0
 if q>=40:return 0
 v=G(b,w,k,c)
 if not v:return -Z+pl
 if d<=0 and v[0][2]==0:
  s=E(b,w,k);return s if c==0 else -s
 o=(b,w,k,c,q);t=T.get(o);m2=None
 if t:
  m2=t[3]
  if t[0]>=d:
   if t[2]==0:return t[1]
   if t[2]==1 and t[1]>=y:return t[1]
   if t[2]==2 and t[1]<=a:return t[1]
 def O(v):
  f,t2,p,z=v
  if v==m2:return 6000000
  if p:return 5000000+p.bit_count()*1000+(p&k).bit_count()*500+(100 if z else 0)
  return 4000000 if z else 0
 v.sort(key=O,reverse=True)
 a0=a;be=-Z-1;bm=v[0]
 for f,t2,p,z in v:
  nb,nw,nk=M(b,w,k,c,f,t2,p,z)
  s=-S(nb,nw,nk,c^1,0 if p else q+1,d-1,-y,-a,pl+1)
  if W:return 0
  if s>be:be=s;bm=(f,t2,p,z)
  if s>a:a=s
  if a>=y:break
 fl=1 if be>=y else 2 if be<=a0 else 0
 T[o]=(d,be,fl,bm)
 return be
def R(b,w,k,c,q,n):
 global N,L,W
 v=G(b,w,k,c)
 if len(v)==1:return v[0]
 N=0;L=n;W=False;be=v[0]
 for d in range(1,65):
  a=-Z-1;cu=None
  for f,t2,p,z in v:
   nb,nw,nk=M(b,w,k,c,f,t2,p,z)
   s=-S(nb,nw,nk,c^1,0 if p else q+1,d-1,-Z-1,-a,1)
   if W:break
   if s>a:a=s;cu=(f,t2,p,z)
  if W or cu is None:break
  be=cu
  if a>=Z-128:break
 return be
def p(a,b):
 q=r.Request(U+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with r.urlopen(q) as x:return json.load(x)
 except e.HTTPError as ex:sys.exit(ex.code)
def C(o,lg):
 q=o.split();b=w=k=0
 for i,ch in enumerate(q[0]):
  if ch=='b':b|=1<<i
  elif ch=='B':b|=1<<i;k|=1<<i
  elif ch=='w':w|=1<<i
  elif ch=='W':w|=1<<i;k|=1<<i
 c=0 if q[1]=='b' else 1;f,t2,ca,cz=R(b,w,k,c,int(q[2]),15000);wn=set();m=ca
 while m:
  l=m&-m;wn.add(l.bit_length()-1);m^=l
 for mv in lg:
  sq=[mv[i:i+2] for i in range(0,len(mv),2)]
  if Q(sq[0])==f and Q(sq[-1])==t2:
   gt=set()
   for a,b in zip(sq,sq[1:]):
    fa=ord(a[0])-97;ra=int(a[1])-1;fb=ord(b[0])-97;rb=int(b[1])-1
    if abs(ra-rb)==2:gt.add(((ra+rb)//2)*4+(((fa+fb)//2)>>1))
   if gt==wn:return mv
 return lg[0]
while True:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=p("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
