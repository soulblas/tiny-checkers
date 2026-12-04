import json,os,urllib.request
U=os.environ['MAKEFUN_ENV_URL'];F="abcdefgh"
def ix(f,r):return r*4+(f-(r&1))//2
N2I={}
for i in range(32):
 r=i//4;N2I[F[i%4*2+(r&1)]+str(r+1)]=i
L=0xEEEEEEEE;R=0x77777777;M=0xFFFFFFFF;E=0x0F0F0F0F;O=0xF0F0F0F0
def ul(x):return(((x&L&E)<<3)|((x&O)<<4))&M
def ur(x):return(((x&E)<<4)|((x&R&O)<<5))&M
def dl(x):return(x&L&E)>>5|(x&O)>>4
def dr(x):return(x&E)>>4|(x&R&O)>>3
ROW=[15<<4*r for r in range(8)];CEN=0x246600;AW=[0,0,4,8,12,16,24,0]
def st(p):
 q=p.split();b=q[0];c=q[1]=='w';bm=bk=wm=wk=0
 for i,ch in enumerate(b):
  if ch=='b':bm|=1<<i
  elif ch=='B':bk|=1<<i
  elif ch=='w':wm|=1<<i
  elif ch=='W':wk|=1<<i
 return bm,bk,wm,wk,c
def gen(s):
 bm,bk,wm,wk,c=s
 if c:om,ok,em,ek=wm,wk,bm,bk
 else:om,ok,em,ek=bm,bk,wm,wk
 e=em|ek;oc=bm|bk|wm|wk;o=[];p=om|ok
 if c:dn=(dl,dr);ka=(ul,ur,dl,dr)
 else:dn=(ul,ur);ka=(ul,ur,dl,dr)
 h=0
 for f in dn:
  a=f(om)&e
  if a and f(a)&~oc:h=1;break
 if not h:
  for f in ka:
   a=f(ok)&e
   if a and f(a)&~oc:h=1;break
 while h and p:
  bb=p&-p;i=bb.bit_length()-1;p^=bb;ds=ka if ok&bb else dn
  z=[(i,oc,e,0)]
  while z:
   q,o2,ee,cp=z.pop();an=0
   for f in ds:
    j=f(1<<q)&(ee|o2)
    if not j:continue
    jb=j&-j
    if not ee&jb:continue
    k=f(jb)
    if not k or o2&k:continue
    an=1;nc=cp|jb;kk=(k&-k).bit_length()-1
    if om&bb and (kk>27 if c==0 else kk<4):o.append((i,kk,nc))
    else:z.append((kk,(o2|1<<kk)&~jb&~(1<<q),ee&~jb,nc))
   if not an and cp:o.append((i,q,cp))
 if o:return o
 p=om|ok
 while p:
  bb=p&-p;i=bb.bit_length()-1;p^=bb
  for f in (ka if ok&bb else dn):
   k=f(bb)&~oc
   if k:o.append((i,k.bit_length()-1,0))
 return o
def ap(s,m):
 bm,bk,wm,wk,c=s;i,k,cp=m
 if c==0:
  if bm>>i&1:bm^=1<<i;t=0
  else:bk^=1<<i;t=1
  wm&=~cp;wk&=~cp
  if t==0 and k>27:bk|=1<<k
  elif t==0:bm|=1<<k
  else:bk|=1<<k
  return bm,bk,wm,wk,1
 if wm>>i&1:wm^=1<<i;t=0
 else:wk^=1<<i;t=1
 bm&=~cp;bk&=~cp
 if t==0 and k<4:wk|=1<<k
 elif t==0:wm|=1<<k
 else:wk|=1<<k
 return bm,bk,wm,wk,0
def ev(s):
 bm,bk,wm,wk,c=s
 m=bm.bit_count()-wm.bit_count()
 v=100*m+170*(bk.bit_count()-wk.bit_count())+100*m*(24-(bm|bk|wm|wk).bit_count())//96
 for r in range(8):
  v+=AW[r]*(bm&ROW[r]).bit_count()-AW[7-r]*(wm&ROW[r]).bit_count()
 v+=8*((bm&15).bit_count()-(wm>>28).bit_count())+7*((bk&CEN).bit_count()-(wk&CEN).bit_count())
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
  if e[1]<2:
   if e[2]>a:a=e[2]
  elif e[2]<b:b=e[2]
  if a>=b:return e[2]
 ms=gen(s)
 if not ms:return -32000+d
 if d<=0 and not ms[0][2]:return ev(s)
 v=kl.get(d)
 ms.sort(key=lambda m:(m!=bm,-m[2].bit_count(),m!=v))
 best=-33000;fl=2;f=1
 for m in ms:
  if f:x=-S(ap(s,m),d-1,-b,-a,tt,kl);f=0
  else:
   x=-S(ap(s,m),d-1,-a-1,-a,tt,kl)
   if a<x<b:x=-S(ap(s,m),d-1,-b,-a,tt,kl)
  if x>best:best=x;bm=m
  if x>a:
   a=x;fl=0
   if a>=b:fl=1;kl[d]=m;break
 tt[s]=(d,fl,best,bm)
 return best
def rt(s,ms,md,lm):
 global N,LM
 N=0;LM=lm;best=ms[0];tt={};kl={}
 for d in range(1,md+1):
  try:
   bb=None;bv=-99999
   for m in ms:
    if bb is None:x=-S(ap(s,m),d-1,-99999,99999,tt,kl)
    else:
     x=-S(ap(s,m),d-1,-bv-1,-bv,tt,kl)
     if x>bv:x=-S(ap(s,m),d-1,-99999,-bv,tt,kl)
    if bb is None or x>bv:bv=x;bb=m
   best=bb;ms.remove(bb);ms.insert(0,bb)
  except AB:break
 return best
def pk(pos,lm,pl):
 s=st(pos);d={}
 for m in lm:
  p=[N2I[m[i:i+2]] for i in range(0,len(m),2)];cp=0
  for a,b in zip(p,p[1:]):
   if abs(a//4-b//4)==2:
    r=(a//4+b//4)//2;f=((a%4)*2+(a//4&1)+(b%4)*2+(b//4&1))//2
    cp|=1<<ix(f,r)
  d[p[0],p[-1],cp]=m
 ms=list(d)
 return d[rt(s,ms,14,max(600,9000-100*pl))]
def po(p,b):
 r=urllib.request.Request(U+p,json.dumps(b).encode(),{'content-type':'application/json'})
 return json.load(urllib.request.urlopen(r))
while 1:
 g=po('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  g=po('/move',{'game':g['game'],'move':pk(g['position'],g['legal_moves'],g['plies'])})
