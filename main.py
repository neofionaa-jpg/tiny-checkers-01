import json,os,urllib.request as u
F="abcdefgh";D=((0,1),(2,3),(0,1,2,3))
S=[];J=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b;S+=[x*4+(y>>1)if 0<=x<8 and 0<=y<8 else-1]
  x,y=r+2*a,f+2*b;J+=[x*4+(y>>1)if 0<=x<8 and 0<=y<8 else-1]
M=[ord(c)-49 for c in"09591110266358847;;8<??;@AAA1110"];Q=[ord(c)-54 for c in"06936<936<?9<B?99?B<9?<639<63960"]
C=(15<<28,15);Z=100000;T={};N=0;L=0;X=0;H=None
def p(s):
 B=W=K=0;w=s.split()
 for i,ch in enumerate(w[0]):
  if ch=='.':continue
  b=1<<i
  if ch in'bB':B|=b
  else:W|=b
  if ch.isupper():K|=b
 return B,W,K,0 if w[1]=='b' else 1
def n(q):
 r=q>>2;return F[(q&3)*2+(r&1)]+str(r+1)
def j(a,q,k,dr,o,t,v,c,O):
 d=0
 for z in dr:
  l=J[q*4+z]
  if l<0 or(o>>l)&1:continue
  m=S[q*4+z]
  if not(t>>m)&1:continue
  d=1;v2=v|(1<<m)
  if not k and(c>>l)&1:O.append(a|(l<<5)|(v2<<10)|(1<<42))
  else:j(a,l,k,dr,o&~(1<<m),t&~(1<<m),v2,c,O)
 if not d and v:O.append(a|(q<<5)|(v<<10))
def g(B,W,K,s):
 v=B if s==0 else W;t=W if s==0 else B;o=B|W;c=C[s];O=[];m=v
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;j(q,q,(K>>q)&1,D[2 if(K>>q)&1 else s],o&~l,t,0,c,O)
 if O:return O
 m=v
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;k=(K>>q)&1
  for z in D[2 if k else s]:
   y=S[q*4+z]
   if y>=0 and not(o>>y)&1:O.append(q|(y<<5)|((0 if k else(1 if(c>>y)&1 else 0))<<42))
 return O
def a(B,W,K,s,v):
 f=v&31;y=(v>>5)&31;c=(v>>10)&0xFFFFFFFF;w=(K>>f)&1;z=w or((v>>42)&1)
 if s==0:B2=(B^(1<<f))|(1<<y);W2=W&~c
 else:W2=(W^(1<<f))|(1<<y);B2=B&~c
 K2=K&~c
 if w:K2^=(1<<f)|(1<<y)
 elif z:K2|=1<<y
 return B2,W2,K2
def e(B,W,K,s):
 m=y=d=0
 for P,V in((B,1),(W,-1)):
  x=P
  while x:
   l=x&-x;q=l.bit_length()-1;x^=l;d+=1;qq=q if V>0 else 31-q
   if(K>>q)&1:m+=200*V;y+=Q[qq]*V
   else:m+=100*V;y+=M[qq]*V
 v=m+y+m*(24-d)//96
 return v if s==0 else-v
def Y(B,W,K,s,v,y,d,A,b,pl):
 global N,X
 N+=1
 if L and N>=L:X=1;return 0
 if v>=40 or y>=400:return 0
 O=g(B,W,K,s)
 if not O:return-Z+pl
 c=(O[0]>>10)!=0
 if d<=0 and not c:return e(B,W,K,s)
 if d<0:d=0
 k=(B,W,K,s,v);en=T.get(k);tm=-1
 if en is not None and en[1]>=d:
  sc,dp,fl,t2=en
  if fl==0 or(fl==1 and sc>=b)or(fl==2 and sc<=A):return sc
  tm=t2
 D2=[]
 for mv in O:
  cp=(mv>>10)&0xFFFFFFFF
  if mv==tm:z=1<<30
  elif cp:z=(1<<28)+100*cp.bit_count()+100*(cp&K).bit_count()+(((mv>>42)&1)<<4)
  elif(mv>>42)&1:z=1<<26
  else:z=H[mv&1023]
  D2.append((-z,mv))
 D2.sort();be=-Z-1;bm=O[0];a0=A
 for _,mv in D2:
  cp=(mv>>10)&0xFFFFFFFF;B2,W2,K2=a(B,W,K,s,mv)
  sc=-Y(B2,W2,K2,s^1,0 if cp else v+1,y+1,d-1,-b,-A,pl+1)
  if X:return 0
  if sc>be:be=sc;bm=mv
  if sc>A:A=sc
  if A>=b:
   if not cp and not((mv>>42)&1):H[mv&1023]+=d*d+1
   break
 fl=2 if be<=a0 else(1 if be>=b else 0);T[k]=(be,d,fl,bm);return be
def r(B,W,K,s,v,y,bd,md=24):
 global N,L,X,H
 H=[0]*1024;O=g(B,W,K,s)
 if not O:return None
 if len(O)==1:return O[0]
 D2=[(0,mv)for mv in O];bm=O[0]
 for d in range(1,md+1):
  N=0;L=0 if d==1 else bd;X=0;al=-Z-1;ab=0;E=[]
  for _,mv in D2:
   cp=(mv>>10)&0xFFFFFFFF;B2,W2,K2=a(B,W,K,s,mv)
   sc=-Y(B2,W2,K2,s^1,0 if cp else v+1,y+1,d-1,-Z-1,Z+1,1)
   if X:ab=1;break
   E.append((-sc,mv))
   if sc>al:al=sc
  if ab:break
  E.sort();bm=E[0][1];D2=E
 return bm
def t(B,W,K,s,v):
 f=v&31;y=(v>>5)&31;c=(v>>10)&0xFFFFFFFF
 if not c:return n(f)+n(y)
 k=(K>>f)&1;dr=D[2 if k else s];cr=C[s];st=[(f,[f],c,(B|W)&~(1<<f),W if s==0 else B)]
 while st:
  q,pa,rm,oc,th=st.pop()
  if q==y and not rm:return''.join(map(n,pa))
  for z in dr:
   l=J[q*4+z];m=S[q*4+z]
   if l<0 or(oc>>l)&1 or not(th>>m)&1 or not(rm>>m)&1:continue
   if not k and(cr>>l)&1:
    if l==y and rm==(1<<m):return''.join(map(n,pa+[l]))
    continue
   st.append((l,pa+[l],rm&~(1<<m),oc&~(1<<m),th&~(1<<m)))
 return n(f)+n(y)
U=os.environ["MAKEFUN_ENV_URL"]
def P(pa,bd):return json.load(u.urlopen(U+pa,json.dumps(bd).encode()))
while 1:
 G=P("/game",{})
 if G["status"]=="done":break
 while G["status"]=="your_move":
  B,W,K,s=p(G["position"]);z=G["position"].split();v=int(z[2]);y=G["plies"];mv=r(B,W,K,s,v,y,10000)
  G=P("/move",{"game":G["game"],"move":t(B,W,K,s,mv)})
