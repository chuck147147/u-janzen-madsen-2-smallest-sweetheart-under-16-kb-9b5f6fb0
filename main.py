import json,os,re
W=lambda s:re.findall(r'\w+',s)
E=os.environ.get
I=E('MAKEFUN_INPUT_DIR','/input')
O=E('MAKEFUN_OUTPUT_DIR','/output')
f=sorted(os.listdir(I))[0]
c=json.load(open(I+'/'+f,encoding='utf-8'))
n,m,h,g=c.values()
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
s={x.lower()for x in W(g)if len(x)>2}
R=[]
for l in h:
 if l.startswith('user: '):
  t=l[6:]
  if any(len(x)>2 and x.lower()in s for x in W(t)):
   for x in W(t):
    if x!='I'and x[0].isupper()and x not in R:R.append(x)
r=f"Oh {n}, {M[m]}!"+(" I remember "+" ".join(R)+"."if R else"")
p=[l[11:]for l in h if l.startswith('companion: ')]
if p and[x.lower()for x in W(r)]==[x.lower()for x in W(p[-1])]:r+=' again'
os.makedirs(O,exist_ok=True)
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':list(dict.fromkeys(x for x in W(g)if x!='I'and x[0].isupper()))})+'\n')
