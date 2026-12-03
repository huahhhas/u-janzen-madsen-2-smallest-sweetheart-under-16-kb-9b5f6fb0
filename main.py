import json,os,re
M={"happy":"yay","sad":"sorry","tired":"rest","anxious":"breathe","angry":"vent","excited":"woohoo","lonely":"beside","bored":"game"}
w=re.compile(r"[^\W_]+").findall
def N(s):return[x for x in w(s)if x!="I"and x[0].isupper()]
f=os.listdir("/input")[0]
n,o,y,e=json.load(open("/input/"+f)).values()
g={x.lower()for x in w(e)if len(x)>2}
s=set(w(n));r=[]
for t in[l[6:]for l in y if l[:6]=="user: "]:
 if any(len(x)>2 and x.lower()in g for x in w(t)):
  for x in N(t):
   if x not in s:s.add(x);r.append(x)
p=f"{n}, {M[o]}! {' '.join(r)} tell me more {len(y)}"
L=[l[11:]for l in y if l[:11]=="companion: "]
if L and[x.lower()for x in w(p)]==[x.lower()for x in w(L[-1])]:p+=" again"
R=list(dict.fromkeys(N(e)))
os.makedirs("/output",exist_ok=True)
open("/output/"+f[:-3]+".out","w").write(json.dumps({"reply":p,"remember":R[:10]}))
