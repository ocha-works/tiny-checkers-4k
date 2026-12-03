import json,os,sys,urllib.request as u
M=10**5
S=[-1]*128
J=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+(y>>1)
Q=lambda s:(int(s[1])-1)*4+(ord(s[0])-97)//2
P=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
K=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
def j(q,k,d,o,t,c,s,a,z):
 y=0
 for w in d:
  l=J[q*4+w]
  if l<0 or o>>l&1:continue
  n=S[q*4+w]
  if not t>>n&1:continue
  y=1
  if not k and(l>=28 if z==0 else l<4):a.append(s|l<<5|(c|1<<n)<<10)
  else:j(l,k,d,o&~(1<<n),t&~(1<<n),c|1<<n,s,a,z)
 if not y and c:a.append(s|q<<5|c<<10)
def g(b,B,w,W,z):
 u,t=(b|B,w|W)if z==0 else(w|W,b|B)
 o=b|B|w|W;Kk=B|W;a=[];m=u
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;k=Kk>>q&1;j(q,k,(0,1,2,3)if k else(0,1)if z==0 else(2,3),o^(1<<q),t,0,q,a,z)
 if a:return a
 m=u
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;k=Kk>>q&1
  for w in (0,1,2,3)if k else(0,1)if z==0 else(2,3):
   y=S[q*4+w]
   if y>=0 and not o>>y&1:a.append(q|y<<5)
 return a
def p(s):
 b=B=w=W=0
 for i,c in enumerate(s[:32]):
  if c=='b':b|=1<<i
  elif c=='B':B|=1<<i
  elif c=='w':w|=1<<i
  elif c=='W':W|=1<<i
 return b,B,w,W,0 if s[33]=='b' else 1,int(s[35:])
def v(b,B,w,W,z,n):
 a=0;y=0;m=b|B
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x
  if B>>q&1:a+=130;y+=K[q]
  else:a+=100;y+=P[q]
 m=w|W
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x
  if W>>q&1:a-=130;y-=K[31-q]
  else:a-=100;y-=P[31-q]
 t=a*(24-(b|B|w|W).bit_count())//96
 return a+y+t+2*len(n)if z==0 else-(a+y+t+2*len(n))
def m(b,B,w,W,z,f,t,c):
 if z==0:
  w&=~c;W&=~c
  if B>>f&1:B=(B^(1<<f))|(1<<t)
  elif t>=28:b^=1<<f;B|=1<<t
  else:b=(b^(1<<f))|(1<<t)
 else:
  b&=~c;B&=~c
  if W>>f&1:W=(W^(1<<f))|(1<<t)
  elif t<4:w^=1<<f;W|=1<<t
  else:w=(w^(1<<f))|(1<<t)
 return b,B,w,W
D=0;L=20000;T={};H=[[0]*1024,[0]*1024];C=[[-1,-1] for _ in range(128)]
def s(b,B,w,W,z,q,y,d,a,e,l):
 global D
 D+=1
 if D>L:raise StopIteration
 if q>=40 or y>=400:return 0
 n=g(b,B,w,W,z)
 if not n:return-M+l
 if d<=0 and not n[0]>>10 or l>=120:return v(b,B,w,W,z,n)
 h=(b,B,w,W,z,q)
 r=T.get(h)
 t=-1
 if r:
  t=r[3]
  if r[0]>=d:
   c=r[1];o=r[2];c=c-l if c>M-200 else c+l if c<-M+200 else c
   if o==1 or o==2 and c>=e or o==3 and c<=a:return c
 o=[]
 for x in n:
  f=x&31;u=(x>>5)&31;c=x>>10
  if x==t:o1=1000000
  elif c:o1=10000+100*c.bit_count()+30*(c&(B|W)).bit_count()+(500 if(z==0 and u>=28)or(z==1 and u<4)else 0)
  else:
   k=C[l];d1=f*32+u
   if d1==k[0] or d1==k[1]:o1=5000
   else:o1=H[z][d1]
  o.append((o1,x))
 o.sort(key=lambda t:-t[0])
 a0=a;B1=-M-1;B2=o[0][1]
 for _,x in o:
  f=x&31;u=(x>>5)&31;c=x>>10
  nb,nB,nw,nW=m(b,B,w,W,z,f,u,c)
  sc=-s(nb,nB,nw,nW,z^1,0 if c else q+1,y+1,d-1,-e,-a,l+1)
  if sc>B1:B1=sc;B2=x
  if sc>a:a=sc
  if a>=e:
   if not c:
    k=C[l];d1=f*32+u
    if k[0]!=d1:k[1]=k[0];k[0]=d1
    H[z][d1]+=d*d+1
   break
 o2=3 if B1<=a0 else 2 if B1>=e else 1
 T[h]=(d,B1+l if B1>M-200 else B1-l if B1<-M+200 else B1,o2,B2)
 return B1
def r(b,B,w,W,z,q,y):
 global D
 if len(T)>1<<18:T.clear()
 n=g(b,B,w,W,z)
 if len(n)==1:return n[0]
 o=[(0,x) for x in n];D=0
 for d in range(1,13):
  a=-M-1;o2=[];F2=0
  try:
   for _,x in o:
    f=x&31;u=(x>>5)&31;c=x>>10
    nb,nB,nw,nW=m(b,B,w,W,z,f,u,c)
    sc=-s(nb,nB,nw,nW,z^1,0 if c else q+1,y+1,d-1,-M-1,-a,1)
    o2.append((sc,x))
    if sc>a:a=sc
  except StopIteration:F2=1
  if F2:break
  o2.sort(key=lambda t:-t[0]);o=o2
  if o[0][0]>=M-200:break
 return o[0][1]
U=os.getenv("MAKEFUN_ENV_URL")or sys.exit(1)
def q(p,y):
 R2=u.Request(U+p,data=json.dumps(y).encode())
 try:
  with u.urlopen(R2)as z:return json.load(z)
 except Exception:sys.exit()
while 1:
 G=q("/game",{})
 if G["status"]=="done":break
 while G["status"]=="your_move":
  b,B,w,W,z,t=p(G["position"])
  x=r(b,B,w,W,z,t,G["plies"])
  f=x&31;o=(x>>5)&31
  A=next((y for y in G["legal_moves"] if Q(y[:2])==f and Q(y[-2:])==o),G["legal_moves"][0])
  G=q("/move",{"game":G["game"],"move":A})
