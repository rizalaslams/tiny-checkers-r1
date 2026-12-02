import json,os,sys,urllib.request
A=[];N=[]
for i in range(32):
 r=i>>2;f=2*(i&3)+(r&1);A.append("abcdefgh"[f]+str(r+1))
 R=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r2=r+dr;f2=f+df
  R.append(r2*4+((f2-(r2&1))>>1) if 0<=r2<8 and 0<=f2<8 else -1)
 N.append(tuple(R))
SR=[sum(1<<i for i in range(32) if N[i][d]>=0) for d in range(4)]
PR=(sum(1<<i for i in range(32) if not i>>2&1),sum(1<<i for i in range(32) if i>>2&1))
DQ=((3,4),(4,5),(-5,-4),(-4,-3))
SP=[(SR[d]&PR[q],DQ[d][q],d) for d in range(4)for q in range(2)]
RM=[sum(1<<(r*4+k) for k in range(4)) for r in range(8)]
WB=(6,0,2,4,6,8,10,0)
POS=[min(i>>2,7-(i>>2))+min(f,7-f) for i in range(32) for f in[2*(i&3)+(i>>2&1)]]
U=0xFFFFFFFF
NODE=0
K=lambda m:(-m[2].bit_count(),-POS[m[1]])
sh=lambda x,d:x<<d if d>0 else x>>-d
def gen(s,mm,mk,om,ok):
 occ=mm|mk|om|ok;emp=~occ&U
 en=om|ok;fwd=(0,1,2,3)[2*(s=="w"):]
 caps=[];ob=0
 for kd,p in((0,mm),(1,mk)):
  for M,dl,d in SP:
   if kd==0 and d not in fwd:continue
   v=sh(p&M,dl)&en&SR[d]
   while v:
    vb=v&-v;v^=vb;ob|=1<<vb.bit_length()-1-dl
  while ob:
   b=ob&-ob;ob^=b;o=b.bit_length()-1
   caps+=jmp(s,kd==1,o,o,0,(o,),occ^b,om,ok,fwd)
 if caps:return caps
 mv=[]
 for kd,p in((0,mm),(1,mk)):
  for M,dl,d in SP:
   if kd==0 and d not in fwd:continue
   t=sh(p&M,dl)&emp
   while t:
    tb=t&-t;t^=tb;ti=tb.bit_length()-1
    mv.append((ti-dl,ti,0,(ti-dl,ti)))
 return mv
def jmp(s,kg,o,c,cp,ph,oc,om,ok,fd):
 out=[];en=om|ok
 for d in((0,1,2,3) if kg else fd):
  m=N[c][d]
  if m>=0 and en>>m&1 and not cp>>m&1:
   l=N[m][d]
   if l>=0 and not oc>>l&1 and not cp>>l&1:
    nc=cp|1<<m;np=ph+(l,)
    if not kg and l>>2==(7 if s=="b" else 0):out.append((o,l,nc,np))
    else:
     q=jmp(s,kg,o,l,nc,np,oc,om,ok,fd)
     out+=q if q else[(o,l,nc,np)]
 return out
def ab(d,a,b,mm,mk,om,ok,s,nc,pl):
 global NODE
 NODE+=1
 if nc>=40:return 0
 mv=gen(s,mm,mk,om,ok)
 if not mv:return -30000+pl
 if d<=0 and not mv[0][2]:return ev(s,mm,mk,om,ok)
 mv.sort(key=K)
 ns="bw"[s=="b"];R=0 if s=="b" else 7
 for o,l,cap,p in mv:
  k=mk>>o&1;x,y=(mm^1<<o,mk) if k==0 else(mm,mk^1<<o)
  z=om&~cap;w=ok&~cap
  if k or l>>2==R:y|=1<<l
  else:x|=1<<l
  v=-ab(d-1,-b,-a,z,w,x,y,ns,0 if cap else nc+1,pl+1)
  if v>a:
   a=v
   if a>=b:break
 return a
def ev(s,mm,mk,om,ok):
 W=WB if s=="b" else WB[::-1]
 sc=100*(mm.bit_count()-om.bit_count())+150*(mk.bit_count()-ok.bit_count())
 for r in range(8):sc+=W[r]*(mm&RM[r]).bit_count()-W[7-r]*(om&RM[r]).bit_count()
 C=RM[3]|RM[4]
 return sc+4*((mk&C).bit_count()-(ok&C).bit_count())
def think(s,mm,mk,om,ok,nc,budget):
 global NODE
 NODE=0
 mv=gen(s,mm,mk,om,ok)
 if len(mv)==1:return"".join(A[q] for q in mv[0][3])
 mv.sort(key=K)
 best=mv[0][3]
 ns="bw"[s=="b"];R=0 if s=="b" else 7
 for d in range(1,19):
  if NODE>=budget:break
  sc=[];a=-40000
  for o,l,cap,p in mv:
   k=mk>>o&1;x,y=(mm^1<<o,mk) if k==0 else(mm,mk^1<<o)
   z=om&~cap;w=ok&~cap
   if k or l>>2==R:y|=1<<l
   else:x|=1<<l
   v=-ab(d-1,-40000,-a,z,w,x,y,ns,0 if cap else nc+1,1)
   sc+=v,
   if v>a:a=v
  mv=[m for _,m in sorted(zip(sc,mv),key=lambda t:-t[0])]
  best=mv[0][3]
 return"".join(A[q] for q in best)
def bud(rt,pl):
 b=4000 if rt<700 else 12000 if rt<1100 else 80000
 return b if pl<120 else b//3
def post(u,p,b):
 q=urllib.request.Request(u+p,data=json.dumps(b).encode())
 return json.load(urllib.request.urlopen(q))
def run():
 u=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
 while 1:
  g=post(u,"/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   f=g["position"].split()
   bm=bk=wm=wk=0
   for i,ch in enumerate(f[0]):
    if ch=="b":bm|=1<<i
    elif ch=="B":bk|=1<<i
    elif ch=="w":wm|=1<<i
    elif ch=="W":wk|=1<<i
   s=f[1]
   a=(bm,bk,wm,wk) if s=="b" else (wm,wk,bm,bk)
   st=think(s,*a,int(f[2]),bud(g["opponent_rating"],g["plies"]))
   if st not in g["legal_moves"]:st=min(g["legal_moves"])
   g=post(u,"/move",{"game":g["game"],"move":st})
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
if __name__=="__main__":run()
