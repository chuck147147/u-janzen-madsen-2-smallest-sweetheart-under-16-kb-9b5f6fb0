import json,os,re
W=lambda s:re.findall(r'\w+',s)
L=lambda s:[x.lower()for x in W(s)]
E=os.environ.get
I=E('MAKEFUN_INPUT_DIR','/input')
O=E('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
c=json.load(open(I+'/'+f,encoding='utf-8'))
n,m,h,g=c.values()
t='happy yay sad hug tired nap anxious calm angry vent excited hype lonely alone bored game'.split()
w=t[t.index(m)+1]
s={x for x in L(g)if len(x)>2}
R=[];p=''
for l in h:
 if l[0]=='u':
  v=W(l[6:])
  if any(len(x)>2 and x.lower()in s for x in v):
   for x in v:
    if x!='I'and x[0].isupper()and x not in R:R.append(x)
 else:p=l[11:]
r=f"Oh {n}, {w}!"+(" I remember "+" ".join(R)+"."if R else"")
if p and L(r)==L(p):r+=' again'
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':list(dict.fromkeys(x for x in W(g)if x!='I'and x[0].isupper()))})+'\n')
