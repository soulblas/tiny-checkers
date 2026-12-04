import json,os,sys,urllib.request
U=os.environ['MAKEFUN_ENV_URL'];F="abcdefgh"
def ix(f,r):return r*4+(f-(r&1))//2
def sq(i):
 r=i//4;return F[(i%4)*2+(r&1)]+str(r+1)
NAMES=[sq(i) for i in range(32)];N2I={n:i for i,n in enumerate(NAMES)}
NB=[[-1]*4 for _ in range(32)];JL=[[-1]*4 for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1)
 for d,(df,dr) in enumerate(((-1,-1),(1,-1),(-1,1),(1,1))):
  f1,r1=f+df,r+dr
  if 0<=f1<8 and 0<=r1<8:
   NB[i][d]=ix(f1,r1)
   f2,r2=f+2*df,r+2*dr
   if 0<=f2<8 and 0<=r2<8:JL[i][d]=ix(f2,r2)
DF=((2,3),(0,1));ROW=[15<<(4*r) for r in range(8)]
W=[0,0,2,4,6,8,12,0];CEN=0x00246600
def start(p):
 q=p.split();b=q[0];c=0 if q[1]=='b' else 1
 bm=bk=wm=wk=0
 for i,ch in enumerate(b):
  if ch=='b':bm|=1<<i
  elif ch=='B':bk|=1<<i
  elif ch=='w':wm|=1<<i
  elif ch=='W':wk|=1<<i
 return (bm,bk,wm,wk,c)
def gen(s):
 bm,bk,wm,wk,c=s
 if c:om,ok,em,ek=wm,wk,bm,bk
 else:om,ok,em,ek=bm,bk,wm,wk
 e=em|ek;occ=bm|bk|wm|wk;out=[];p=om|ok
 while p:
  bb=p&-p;i=bb.bit_length()-1;p^=bb
  ds=(0,1,2,3) if ok&bb else DF[c]
  st=[(i,occ,e,0)]
  while st:
   q,o,ee,cp=st.pop();an=False
   for d in ds:
    j=NB[q][d];k=JL[q][d]
    if j>=0 and k>=0 and (ee>>j)&1 and not (o>>k)&1:
     an=True;nc=cp|1<<j
     if om&bb and (k//4==7 if c==0 else k//4==0):out.append((i,k,nc))
     else:st.append((k,(o|1<<k)&~(1<<j)&~(1<<q),ee&~(1<<j),nc))
   if not an and cp:out.append((i,q,cp))
 if out:return out
 p=om|ok
 while p:
  bb=p&-p;i=bb.bit_length()-1;p^=bb
  ds=(0,1,2,3) if ok&bb else DF[c]
  for d in ds:
   k=NB[i][d]
   if k>=0 and not (occ>>k)&1:out.append((i,k,0))
 return out
def ap(s,m):
 bm,bk,wm,wk,c=s;i,k,cp=m;b=1<<i;z=1<<k
 if c==0:
  if bm&b:bm^=b;t=0
  else:bk^=b;t=1
  wm&=~cp;wk&=~cp
  if t==0 and k//4==7:bk|=z
  elif t==0:bm|=z
  else:bk|=z
  return(bm,bk,wm,wk,1)
 if wm&b:wm^=b;t=0
 else:wk^=b;t=1
 bm&=~cp;bk&=~cp
 if t==0 and k//4==0:wk|=z
 elif t==0:wm|=z
 else:wk|=z
 return(bm,bk,wm,wk,0)
def ev(s):
 bm,bk,wm,wk,c=s
 v=100*(bm.bit_count()-wm.bit_count())+175*(bk.bit_count()-wk.bit_count())
 for r in range(8):
  v+=W[r]*(bm&ROW[r]).bit_count()-W[7-r]*(wm&ROW[r]).bit_count()
 v+=8*((bm&15).bit_count()-(wm&(15<<28)).bit_count())
 v+=2*((bk&CEN).bit_count()-(wk&CEN).bit_count())
 return v if c==0 else -v
class AB(Exception):pass
N=0;LM=0
def S(s,d,a,b,tt,kl):
 global N
 N+=1
 if N>LM:raise AB
 e=tt.get(s);bm=e[3] if e else None
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:
   if e[2]>a:a=e[2]
  elif e[2]<b:b=e[2]
  if a>=b:return e[2]
 ms=gen(s)
 if not ms:return -32000+d
 if d<=0 and not ms[0][2]:return ev(s)
 if d<=-8:return ev(s)
 v=kl.get(d)
 ms.sort(key=lambda m:(m!=bm,-m[2].bit_count(),m!=v))
 best=-33000;fl=2
 for mv in ms:
  x=-S(ap(s,mv),d-1,-b,-a,tt,kl)
  if x>best:best=x;bm=mv
  if x>a:
   a=x;fl=0
   if a>=b:fl=1;kl[d]=mv;break
 tt[s]=(d,fl,best,bm)
 return best
def root(s,ms,md,lim):
 global N,LM
 N=0;LM=lim;best=ms[0];tt={};pr={}
 for d in range(1,md+1):
  try:
   bb=None;bv=-99999
   for mv in ms:
    x=-S(ap(s,mv),d-1,-99999,(-bv if bb is not None else 99999),tt,pr)
    if bb is None or x>bv:bv=x;bb=mv
   best=bb;ms.remove(bb);ms.insert(0,bb)
  except AB:break
 return best
def pick(pos,lm,pl):
 s=start(pos);d={}
 for mv in lm:
  p=[N2I[mv[i:i+2]] for i in range(0,len(mv),2)];cp=0
  for a,b in zip(p,p[1:]):
   if abs(a//4-b//4)==2:
    r=(a//4+b//4)//2;f=((a%4)*2+(a//4&1)+(b%4)*2+(b//4&1))//2
    cp|=1<<ix(f,r)
  d[(p[0],p[-1],cp)]=mv
 return d[root(s,list(d),12,max(1200,9000-60*pl))]
def post(p,b):
 q=urllib.request.Request(U+p,json.dumps(b).encode(),{'content-type':'application/json'})
 return json.load(urllib.request.urlopen(q))
while 1:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  g=post('/move',{'game':g['game'],'move':pick(g['position'],g['legal_moves'],g['plies'])})
 print("game",g.get('game'),g.get('outcome'),g.get('reason'),file=sys.stderr)
print("done",g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
