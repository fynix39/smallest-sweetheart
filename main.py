import json,re,glob
W=re.compile(r'[^\W_]+').findall
M={'hp':'yay','sd':'hug','tr':'nap','ax':'calm','ag':'vent','ec':'hype','ln':'alone','br':'game'}
def N(s):return[w for w in W(s)if w!='I'and w[0].isupper()]
i=glob.glob('/input/*.in')[0]
d=json.load(open(i))
g=d['message']
m={w.lower()for w in W(g)if len(w)>2}
r=[]
for h in d['history']:
 if h[:6]=='user: 'and{w.lower()for w in W(h[6:])if len(w)>2}&m:r+=[n for n in N(h[6:])if n not in r]
o='Oh %s %s I remember %s too'%(d['name'],M[d['mood'][0]+d['mood'][2]],', '.join(r)or'you')
open('/output/'+i[7:-3]+'.out','w').write(json.dumps({'reply':o,'remember':N(g)})+'\n')
