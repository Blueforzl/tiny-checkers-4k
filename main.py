import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
S=[chr(97+f)+str(r+1) for r in range(8) for f in range(8) if (r+f)%2==0]
G=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;d=[]
 for dr,dc in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=b=-1
  if 0<=r+dr<8 and 0<=f+dc<8:a=(r+dr)*4+((f+dc-(r+dr)%2)//2)
  if 0<=r+2*dr<8 and 0<=f+2*dc<8:b=(r+2*dr)*4+((f+2*dc-(r+2*dr)%2)//2)
  d.append((a,b))
 G.append(d)
M={'b':1,'B':2,'w':-1,'W':-2}
def gen(B,s):
 C=[];Q=[]
 def jp(D,i,p,pa,ca):
  x=0
  for a,b in G[i]:
   if b>=0 and D[a]*s<0 and not D[b] and (abs(p)==2 or b//4-i//4==2*s):
    x=1;E=D[:];E[i]=0;E[a]=0
    if abs(p)==1 and b//4==(7 if s>0 else 0):E[b]=2*s;C.append((pa+(b,),ca+(a,)))
    else:E[b]=p;jp(E,b,p,pa+(b,),ca+(a,))
  if not x and ca:C.append((pa,ca))
 for i,p in enumerate(B):
  if p*s>0:
   jp(B,i,p,(i,),())
   if abs(p)==2:
    for a,b in G[i]:
     if a>=0 and not B[a]:Q.append(((i,a),()))
   else:
    for a,b in G[i]:
     if a>=0 and not B[a] and a//4-i//4==s:Q.append(((i,a),()))
 return C or Q
def ap(B,m,s):
 D=B[:];pa,ca=m;p=D[pa[0]];D[pa[0]]=0
 for c in ca:D[c]=0
 D[pa[-1]]=2*s if abs(p)==1 and pa[-1]//4==(7 if s>0 else 0) else p
 return D
def ev(B,s):
 t=0
 for i,p in enumerate(B):
  if p:
   r=i//4;f=(i%4)*2+r%2;v=100 if abs(p)==1 else 155
   if abs(p)==1:v+=(r if p>0 else 7-r)*6+(4 if r==(0 if p>0 else 7) else 0)+min(f,7-f)+(8 if r==(6 if p>0 else 1) else 0)
   else:v+=(min(f,7-f)+min(r,7-r))*3
   t+=v if p>0 else -v
 return t*s
T={};N=[0];BG=[12000];O=[0]
class X(Exception):pass
def sr(B,s,d,a,b,pl,py):
 N[0]+=1
 if N[0]>BG[0]:raise X
 if pl>=40:return 0
 k=(tuple(B),s,pl);z=T.get(k)
 if z and z[0]>=d:
  if z[2]==0:return z[1]
  if z[2]==1:a=max(a,z[1])
  else:b=min(b,z[1])
  if a>=b:return z[1]
 ms=gen(B,s)
 if not ms:return-100000+py
 if d<=0 and not ms[0][1]:return ev(B,s)
 A=a;bm=None;bv=-10**9
 if z and z[3] in ms:ms.remove(z[3]);ms.insert(0,z[3])
 for m in ms:
  v=-sr(ap(B,m,s),-s,d-1,-b,-a,0 if m[1] else pl+1,py+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=b:break
 T[k]=(d,bv,0 if A<bv<b else 1 if bv>=b else 2,bm)
 if len(T)>200000:T.clear()
 return bv
def choose(po,lg):
 w=po.split();B=[M.get(c,0) for c in w[0]];s=1 if w[1]=='b' else -1;pl=int(w[2])
 if len(lg)==1:return lg[0]
 ms=gen(B,s);st=lambda m:''.join(S[i] for i in m[0])
 ms.sort(key=lambda m:(-len(m[1]),-(m[0][-1]//4) if s>0 else m[0][-1]//4))
 bt=None;bs=-10**9;N[0]=0;BG[0]=6000 if O[0]>16000000 else 20000
 try:
  for d in range(1,13):
   a=-10**9;cb=None;cs=-10**9
   for m in ms:
    v=-sr(ap(B,m,s),-s,d-1,-10**9,-a,0 if m[1] else pl+1,1)
    if v>cs:cs=v;cb=m
    if v>a:a=v
   bt,bs=cb,cs;ms.remove(cb);ms.insert(0,cb)
 except X:pass
 O[0]+=N[0]
 if bt is None:
  bt=max(ms,key=lambda m:ev(ap(B,m,s),-s))
 return st(bt)
def post(p,y):
 q=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except e.HTTPError as x:sys.exit(f"{p}: HTTP {x.code} {x.read().decode(errors='replace')}")
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:m=choose(g["position"],g["legal_moves"])
  except Exception:m=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":m})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
