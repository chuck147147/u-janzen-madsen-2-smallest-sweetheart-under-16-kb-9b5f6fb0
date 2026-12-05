import json,os,re
W=lambda s:re.findall(r'\w+',s)
L=lambda s:[x.lower()for x in W(s)]
N=lambda s:[x for x in W(s)if x!='I'and x[0].isupper()]
E=os.environ.get
I=E('MAKEFUN_INPUT_DIR','/input')
O=E('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
n,m,h,g=json.load(open(I+'/'+f,'rb')).values()
t='happy yay sad hug tired nap anxious calm angry vent excited hype lonely alone bored game'.split()
w=t[t.index(m)+1]
s=set(L(g))
R=[];p=''
for l in h:
 if l[0]=='u':
  if any(len(x)>2 and x.lower()in s for x in W(l[6:])):R+=N(l[6:])
 else:p=l[11:]
r=f"{n}, {w}!"+(f" I recall {' '.join(dict.fromkeys(R))}."if R else"")
if p and L(r)==L(p):r+=' again'
open(O+'/'+f[:-2]+'out','w').write(json.dumps({'reply':r,'remember':[*dict.fromkeys(N(g))]}))
