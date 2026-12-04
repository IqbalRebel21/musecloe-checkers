import json,os,random,sys,urllib.request as W
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
M=100000;B=14000;V=130
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for q in range(32):
 r,f=q>>2,(q&3)*2+(q>>2&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[q][d]=x*4+(y>>1)
P=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
Q=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
R=random.Random(20261201);Z=[[R.getrandbits(64) for _ in range(32)] for _ in range(4)]
def C(p):return(p<0)*2+(abs(p)>1)
def K(p,l):return abs(p)<2 and(l>27 if p>0 else l<4)
def D(p,s):return range(4)if abs(p)==2 else(2*(s<0),2*(s<0)+1)
def j(b,q,p,t,c,d,o):
 a=False
 for x in d:
  l=J[q][x]
  if l<0 or b[l]:continue
  n=S[q][x];v=b[n]
  if not v or v*p>0:continue
  a=True;b[q]=0;b[n]=0;b[l]=p;w=c|1<<n
  if K(p,l):o.append((t+(l,),w))
  else:j(b,l,p,t+(l,),w,d,o)
  b[q]=p;b[n]=v;b[l]=0
 if not a and c:o.append((t,c))
def g(b,s):
 o=[];u=[]
 for q in range(32):
  p=b[q]
  if p*s>0:
   d=D(p,s);j(b,q,p,(q,),0,d,o)
   for x in d:
    t=S[q][x]
    if t+1 and not b[t]:u.append(((q,t),0))
 if o:return o,1
 return u,0
def E(b,w):
 m=p=n=0
 for q in range(32):
  v=b[q]
  if v:
   n+=1;u=v//abs(v);h=q if v>0 else 31-q;k=abs(v)==2;m+=u*(V if k else 100);p+=u*(Q[h]if k else P[h])
 return(m+p+m*(24-n)//96)*w
class X(Exception):pass
T={};Y=(1<<18)-1;L={};I={};N=0;G=0
def k(b,m):
 global G
 t,c=m;f,l=t[0],t[-1];p=b[f];b[f]=0;G^=Z[C(p)][f];o=[];w=c
 while w:y=w&-w;q=y.bit_length()-1;v=b[q];o+=[(q,v)];b[q]=0;G^=Z[C(v)][q];w^=y
 n=2*p//abs(p)if K(p,l)else p;b[l]=n;G^=Z[C(n)][l]
 return(p,o,G)
def u(b,m,o):
 global G
 t=m[0];p,a,h=o;b[t[-1]]=0
 for q,v in a:b[q]=v
 b[t[0]]=p;G=h
def o(b,v,c,t,s,y):
 def z(m):
  a,e=m;w=K(b[a[0]],a[-1])
  if m==t:return 1<<20
  if e:return 10000+100*e.bit_count()+(50 if w else 0)
  if w:return 9000
  if m==L.get(y):return 8000
  return I.get(a[0]<<5|a[-1],0)
 return sorted(v,key=z,reverse=True)
def s(b,w,d,a,e,y,q,z):
 global N
 N+=1
 if N>B:raise X
 if q>=40 or z>=400:return 0
 v,c=g(b,w)
 if not v:return-M+y
 if d<=-16 or d<=0 and not c:return E(b,w)
 K_=G^q<<57^(w<0)<<63;n=T.get(K_&Y);t=None
 if n and n[0]==K_:
  if n[1]>=d:
   f=n[2];f+=y if f<-M+200 else(-y if f>M-200 else 0)
   if n[3]==0 or n[3]==1 and f>=e or n[3]==2 and f<=a:return f
  t=n[4]
 v=o(b,v,c,t,w,y);A=a;x=-M-1;B_=v[0]
 for i,m in enumerate(v):
  O=k(b,m);Q_=0 if m[1] else q+1
  if i==0:f=-s(b,-w,d-1,-e,-a,y+1,Q_,z+1)
  else:
   f=-s(b,-w,d-1,-a-1,-a,y+1,Q_,z+1)
   if a<f<e:f=-s(b,-w,d-1,-e,-a,y+1,Q_,z+1)
  u(b,m,O)
  if f>x:x=f;B_=m
  if f>a:a=f
  if a>=e:
   if not m[1]:L[y]=m;H_=m[0][0]<<5|m[0][-1];I[H_]=I.get(H_,0)+d*d+1
   break
 F_=1 if x>=e else(2 if x<=A else 0);H_=x+(y if x>M-200 else(-y if x<-M+200 else 0))
 T[K_&Y]=(K_,d,H_,F_,B_)
 return x
def r(b,w,q,z):
 global N,G
 N=0;G=0
 for h,p in enumerate(b):
  if p:G^=Z[C(p)][h]
 v,c=g(b,w)
 if not v:return ((),0),0
 if len(v)==1:return v[0],0
 B_=v[0];S_=0
 try:
  for d in range(1,40):
   a=-M-1
   for m in v:
    U_=k(b,m);Q_=0 if m[1] else q+1;f=-s(b,-w,d-1,-M-1,-a,1,Q_,z+1);u(b,m,U_)
    if f>a:a=f;B_=m;S_=f
   v.remove(B_);v.insert(0,B_)
   if abs(S_)>M-1000:break
 except X:pass
 return B_,S_
def p(a,o):
 try:return json.load(W.urlopen(W.Request(U+a,json.dumps(o).encode())))
 except Exception as x:sys.exit(f"{a}: {x}")
def v(t):
 f=t.split();d={"b":1,"B":2,"w":-1,"W":-2};b=[d.get(c,0)for c in f[0]]
 return b,2*(f[1]=="b")-1,int(f[2])
def e(l):
 d={}
 for m in l:
  t=tuple((int(m[i+1])-1)*4+(ord(m[i])-97)//2 for i in range(0,len(m),2));c=0
  for x,y in zip(t,t[1:]):
   A,B=x>>2,y>>2
   if abs(B-A)==2:c|=1<<((A+B)*2+((x&3)+(y&3)+(A&1))//2)
  d[(t[0],t[-1],c)]=m
 return d
while True:
 h=p("/game",{})
 if h["status"]=="done":break
 while h["status"]=="your_move":
  b,y,q=v(h["position"]);m,S_=r(b,y,q,h["plies"])
  if not m[0]:break
  s_=e(h["legal_moves"]).get((m[0][0],m[0][-1],m[1]))or h["legal_moves"][0]
  h=p("/move",{"game":h["game"],"move":s_})
