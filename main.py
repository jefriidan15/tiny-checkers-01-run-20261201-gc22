import os,json,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
NB=18000
NN=0
TT={}
HI={}
KI={}
N=[[-1]*4 for _ in range(32)]
M=['']*32
G=[0]*32
V=[0]*32
K=[0]*32
for i in range(32):
 r=i//4+1;f=2*(i%4)+(r%2==0)
 M[i]=chr(97+f)+str(r)
 G[i]=(8-r)*4+(7-f)//2
 V[i]=(r-1)*4+10*(r==7)+5*(r==1)
 K[i]=2*(2<=f<=5)+2*(3<=r<=6)
 for d,(a,b) in enumerate(((1,1),(-1,1),(1,-1),(-1,-1))):
  x,y=f+a,r+b
  if 0<=x<8 and 1<=y<=8:N[i][d]=(y-1)*4+x//2
class X(Exception):pass
DS=((0,1),(2,3),(0,1,2,3))
def E(bm,bk,wm,wk,t):
 s=0
 for b,v,q in ((bm,100,V),(bk,160,K)):
  while b:
   l=b&-b;i=l.bit_length()-1;b^=l;s+=v+q[i]
 for b,v,q in ((wm,100,V),(wk,160,K)):
  while b:
   l=b&-b;i=l.bit_length()-1;b^=l;s-=v+q[G[i]]
 return s+4 if t==0 else -s+4
def C(mm,mk,em,ek,t):
 r=[]
 def J(a,b,c,d,s,p,k,pa,cp):
  f=0
  for g in DS[2 if k else t]:
   m=N[s][g]
   if m<0:continue
   q=1<<m
   if not (c|d)&q:continue
   l=N[m][g]
   if l<0 or (a|b|c|d)&(1<<l):continue
   f=1
   z=1<<l
   if k:a2,b2=a,b^p^z
   else:a2,b2=a^p^z,b
   if not k and (l>27 if t==0 else l<4):r.append((pa+(l,),cp|q))
   else:J(a2,b2,c&~q,d&~q,l,z,k,pa+(l,),cp|q)
  if not f and len(pa)>1:r.append((pa,cp))
 for x,kk in ((mm,0),(mk,1)):
  y=x
  while y:
   l=y&-y;s=l.bit_length()-1;y^=l
   J(mm,mk,em,ek,s,l,kk,(s,),0)
 return r
def S(mm,mk,em,ek,t):
 r=[];o=mm|mk|em|ek
 for x,kk in ((mm,0),(mk,1)):
  y=x
  while y:
   l=y&-y;s=l.bit_length()-1;y^=l
   for g in DS[2 if kk else t]:
    m=N[s][g]
    if m>=0 and not o&(1<<m):r.append(((s,m),0))
 return r
def Y(bm,bk,wm,wk,t,mv):
 pa,cp=mv;f=1<<pa[0];z=1<<pa[-1]
 if t==0:
  if bk&f:return bm,bk^f^z,wm&~cp,wk&~cp
  n=bm^f
  if pa[-1]>27:return n,bk|z,wm&~cp,wk&~cp
  return n|z,bk,wm&~cp,wk&~cp
 if wk&f:return bm&~cp,bk&~cp,wm,wk^f^z
 n=wm^f
 if pa[-1]<4:return bm&~cp,bk&~cp,n,wk|z
 return bm&~cp,bk&~cp,n|z,wk
def F(bm,bk,wm,wk,t,d,a,b,p):
 global NN
 NN+=1
 if NN>NB:raise X
 if t==0:mm,mk,em,ek=bm,bk,wm,wk
 else:mm,mk,em,ek=wm,wk,bm,bk
 cp=C(mm,mk,em,ek,t)
 ao=a;bo=b
 if d<=0:
  if not cp:return E(bm,bk,wm,wk,t)
  mv=cp;bs=-10**9
 else:
  mv=cp or S(mm,mk,em,ek,t)
  if not mv:return -99990+p
  bs=-10**9
 key=(bm,bk,wm,wk,t)
 e=TT.get(key)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  else:b=min(b,e[2])
  if a>=b:return e[2]
 mv.sort(key=lambda m:(-m[1].bit_count(),-(KI.get(p)==m[0]),-HI.get((m[0][0],m[0][-1]),0)))
 if e and e[3] in mv:
  mv.remove(e[3]);mv.insert(0,e[3])
 bmv=mv[0]
 for j,m in enumerate(mv):
  sc=-F(*Y(bm,bk,wm,wk,t,m),1-t,d-1,-b,-a,p+1) if j<1 else -F(*Y(bm,bk,wm,wk,t,m),1-t,d-1,-a-1,-a,p+1)
  if j and a<sc<b:sc=-F(*Y(bm,bk,wm,wk,t,m),1-t,d-1,-b,-sc,p+1)
  if sc>bs:bs,bmv=sc,m
  if sc>a:a=sc
  if a>=b:
   if not m[1]:
    KI[p]=m[0]
    h=(m[0][0],m[0][-1]);HI[h]=HI.get(h,0)+d*d
   break
 if abs(bs)<90000 and len(TT)<300000:
  TT[key]=(d,2 if bs<=ao else 1 if bs>=bo else 0,bs,bmv)
 return bs
def R(bm,bk,wm,wk,t,mv):
 global NN
 NN=0;best=mv[0]
 mv.sort(key=lambda m:(-m[1].bit_count(),-HI.get((m[0][0],m[0][-1]),0)))
 for d in range(1,40):
  try:
   bs=-10**9;bw=mv[0]
   for m in mv:
    sc=-F(*Y(bm,bk,wm,wk,t,m),1-t,d-1,-10**9,10**9,1)
    if sc>bs:bs,bw=sc,m
   best=bw
  except X:break
 return best
def P(h,o):
 q=u.Request(U+h,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception:return None
while 1:
 g=P('/game',{})
 if not g:continue
 if g.get('status')=='done':break
 if g.get('status')!='your_move':continue
 p=g['position'].split()
 bm=bk=wm=wk=0
 for i,c in enumerate(p[0]):
  if c=='b':bm|=1<<i
  elif c=='B':bk|=1<<i
  elif c=='w':wm|=1<<i
  elif c=='W':wk|=1<<i
 t=0 if p[1]=='b' else 1
 if t==0:mv=C(bm,bk,wm,wk,0) or S(bm,bk,wm,wk,0)
 else:mv=C(wm,wk,bm,bk,1) or S(wm,wk,bm,bk,1)
 if not mv:continue
 ch=[R(bm,bk,wm,wk,t,mv)]+mv if len(mv)>1 else mv
 for m in dict.fromkeys(ch):
  s=''.join(M[i] for i in m[0])
  if P('/move',{'game':g['game'],'move':s}):break
 else:
  for s in g.get('legal_moves',[]):
   if P('/move',{'game':g['game'],'move':s}):break
