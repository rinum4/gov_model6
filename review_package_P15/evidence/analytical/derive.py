"""Archive arithmetic only, with no model imports."""
import gzip,json
from pathlib import Path
from math import fsum,log,log1p,ceil
H=Path('article_14_p12h')
P=Path('article_14_p12l')
M=json.loads(Path('article_14_critique/ARTICLE_14_P12L_MANIFEST.json').read_text())
norm=M['service']['norms']; shares=M['service']['groups']; h=1/32
def read(p):
 with gzip.open(p,'rt',encoding='utf8') as f:return json.load(f)
def frac(events,P):
 return {f'{ch}_{g}':min(e['observation'][f'obs_{ch}_{g}_delivered']/(n*s*P) for e in events)
         for ch,n in norm.items() for g,s in shares.items()}
x=json.loads((P/'EXECUTION_RESULTS.json').read_text())
paths={}
for c in x['cells']:
 p=M['cells'][c['cell']-1]['spec']['parameters']
 for label,v in c['classes'].items():
  d=P/v['evidence']
  for policy,b in v['audit']['fixed'].items():
   if label=='REN' and policy=='native':continue
   snap=read(d/('edge_'+'__'.join([policy]*8)+'.json.gz'))
   state=json.loads(snap['after'])['payload']; events=state['events'][-64:]; end=events[-8:]
   marked=0; terms=[]
   for j,e in enumerate(events[:8]):
    entry=min(h*e['observation']['start'],max(0,.05-marked)); marked+=entry
    terms.append(entry*(1-(1-h/p['tau_build'])**(63-j)))
   actual=b['sample']['measurements']['tagged_commissioned']
   path={'path_min_norm':frac(events,state['state']['P']),'terminal_min_norm':frac(end,state['state']['P']),
         'energy_slack':min(e['observation']['E_physical_ceiling']-e['observation']['D_clean'] for e in end),
         'G_unused':min(e['observation']['G_unused'] for e in end),
         'cohort_error':abs(fsum(terms)-actual)}
   for k,q in (('R','R_use'),('Ph','P_draw')):
    z=state['state'][k]; use=fsum(e['observation'][q] for e in end)/8
    path[k]=z; path[k+'_t']=z/use if use else None
   for k,r in (('A','retire'),('Apub','retire_pub'),('K','retire_REN')):
    rate=[e['observation'][r]/e['opening'][k] for e in events if e['opening'][k]>0]
    path[k+'_retirement_range']=[min(rate),max(rate)]
   paths[f"{c['cell']}_{policy}"]=path
def goals(n):
 if n['depth']==2 and n['kind']=='goal':yield n
 for e in n.get('edges',[]):
  if 'child' in e:yield from goals(e['child'])
p12={}
for f in sorted(Path('article_14_p12').glob('S0[45][AB]_[1-4]_*.json.gz')):
 d=read(f); vals=[]
 for n in goals(d['certificate']['payload']['tree']):
  p0=json.loads(n['snapshot'])['payload']; vals.extend(frac(p0['events'][-8:],p0['state']['P']).values())
 if vals:p12[f.name]=min(vals)
p=M['cells'][0]['spec']['parameters']
start=read(P/'evidence/cell1_AUTO/edge_native.json.gz')['evidence']['steps'][0]['opening']
s=json.loads(start)['payload']['state']
phi=p['food_ph']/(1-p['waste']); pathF=.5*norm['F']*s['P']; endF=.9*norm['F']*s['P']
bound=dict(opening=s,R_fastest=s['R']/(p['geo']*p['q']*p['kR']),
 Ph_fastest=s['Ph']/min(p['ph_rate'],p['food_goal']*p['food_ph'],p['food_y']*p['land_food']*p['soil']*p['food_ph']),
 Ph_path_max=s['Ph']/(phi*pathF),Ph_terminal_and_path_max=(s['Ph']-phi*(endF-pathF)*.25)/(phi*pathF),
 Ph_full_norm_max=s['Ph']/(phi*norm['F']*s['P']),
 REN_capacity_offer=min(p['grid'],max(0,p['ren_g']-p['ren_eop'])*p['ren_avail']*(1-min(1,h/p['ren_life']))*p['land_ren']/p['ell']))
times={}
for tau in (1.25,2.5,p['auto_life'],p['ren_life'],1/(1/p['auto_life']+p['auto_wear']),1/(1/p['ren_life']+p['ren_wear'])):
 times[str(tau)]=[h*ceil(log(1-f)/log1p(-h/tau)) for f in (.5,.9,.95)]
(H/'ANALYTICAL_EVIDENCE.json').write_text(json.dumps(dict(paths=paths,p12=p12,bounds=bound,times=times),indent=2)+'\n')
print('bounds',bound);print('times',times)
for k in ('R','Ph','R_t','Ph_t','G_unused','energy_slack','cohort_error'):
 print(k,min(a[k] for a in paths.values()),max(a[k] for a in paths.values()))
print('norms and count',min(min(a['path_min_norm'].values()) for a in paths.values()),min(min(a['terminal_min_norm'].values()) for a in paths.values()),len(p12),min(p12.values()))
print('params',{k:p[k] for k in ('food_goal','food_e','food_ph','waste','home','service_e','ren_g','ren_eop','ren_avail','eta','grid','geo','kR')})
print('retirement',{k:(min(x[k+'_retirement_range'][0] for x in paths.values()),max(x[k+'_retirement_range'][1] for x in paths.values())) for k in ('A','Apub','K')})
