"""Independent research extension. Run: python model.py. No inputs or network required."""
from dataclasses import dataclass,replace,asdict
from itertools import product
from functools import lru_cache
from math import exp,log,log1p,expm1,sqrt
from pathlib import Path
import numpy as np,pandas as pd,json,sys
from scipy.optimize import brentq,minimize
from scipy.integrate import quad,solve_ivp
from scipy.special import expit
OUT=Path("results");OUT.mkdir(exist_ok=True)
def save(name,rows):
 d=pd.DataFrame(rows); d.to_csv(OUT/(name+'.csv'),index=False);return d
def root(g,a,b):
 return brentq(g,a,b,xtol=1e-13)
@dataclass(frozen=True)
class P:
 x:int=1; p:int=0; gamma:float=0.; lam:float=0.
 split:bool=False; psi:float=.5; w:float=0.
 c:float=0.; floor:float=0.; B:float=1.; zeta:float=0.
 # c is per unit of consequential review. floor is in attention units.
 def coeff(self):
  w=self.w or (.7+.6*self.psi)/1.5
  O=.7*exp(-self.p)+.6*self.psi*self.x
  I=.2+.6*(1-self.psi)*self.x
  return w,O,I,.5*self.zeta,.9+2*self.gamma
@lru_cache(None)
def solve(a):
 w,O,I,e,Pn=a.coeff()
 assert 0<=a.floor<a.B and 0<w<1 and a.zeta<1
 d=.5*w*(1-w)*log(O*(1-w)/(I*w)) if a.split else 0.
 def alloc(h):return min(h,max(0.,w*h+d))
 def best(n):
  def dh(h):
   m=alloc(h);u=h-m
   if a.split:
    gain=max(4*O/w*exp(-2*m/w) if m>0 or h==0 else 0.,4*I/(1-w)*exp(-2*u/(1-w)) if u>0 or h==0 else 0.)
   else:gain=4*(O+I)*exp(-2*h)
   return 1/(1+a.B-h-n)+.5*h-e*n-gain
  hi=a.B-n
  h=0. if dh(0)>=0 else hi if dh(hi)<=0 else root(dh,0.,hi)
  mu=max(0.,-dh(h))
  return h,1/(1+a.B-h-n)+.5*n-e*h-Pn/(1+n)+a.c*a.lam+mu
 n=a.floor if best(a.floor)[1]>=0 else a.B if best(a.B)[1]<=0 else root(lambda n:best(n)[1],a.floor,a.B)
 h=best(n)[0];m=alloc(h)
 return dict(h=h,m=m,u=h-m,n=n,w=w)
def state(a,r=1.,dp=2.5,xi=.1,k=.75,beta=1.,scale=True,cap=False,alt=False):
 # r = technical contribution relative to interpretation per unit of actual time
 d=solve(a);m,u,n,w,h=[d[x] for x in ('m','u','n','w','h')]
 flow=(u+r*m)/(1-w+r*w if scale else 1.)
 v=.5+1.5*a.lam*n
 D=2.5*h+dp*a.p
 y=v/(.5+D);z=1+beta*y*y/(1+y*y/4 if cap else 1)
 b=.2+xi*v;A=1.5*flow/b
 R=z*(1-k*(1-exp(-A) if alt else A/(1+A)))
 return dict(**d,flow=flow,v=v,D=D,y=y,z=z,b=b,A=A,R=R,k=k)
H=P();F=P(0,1,.8,1);D=P(0,1);I=P(1,0,.8,1);S=P(1,1);M=P(0,1,.8,0)
named=dict(H=H,F=F,D=D,I=I,S=S,M=M)
def task(a,psi=1.,**kw):return replace(a,split=True,psi=psi,**kw)
def integr(s,A0,T):
 # Exact integral of Eq 5, rational stock response. Stable at large T.
 C=s['A'];b=s['b'];k=s['k']
 return s['R']*T+s['z']*k/((1+C)*b)*log1p((C-A0)*(-expm1(-b*T))/(1+A0))
def rate(s,A0,t):
 A=s['A']+(A0-s['A'])*exp(-s['b']*t)
 return s['z']*(1-s['k']*A/(1+A))
def crossing(fn,init,final):
 if init*final>=0:return None
 top=1.
 while fn(top)*init>0 and top<1e8:top*=2
 return root(fn,1.e-9,top)
def switch(a,b):
 # a is stationary starting case, b new regime
 A0=a['A'];r0=a['R']
 now=rate(b,A0,0);x=now-r0;f=b['R']-r0
 t=crossing(lambda u:rate(b,A0,u)-r0,x,f)
 T=crossing(lambda u:integr(b,A0,u)/u-r0,x,f)
 if t is not None: assert T>t
 return dict(old=r0,initial=now,final=b['R'],instant=t,cumulative=T,
     share=-expm1(-b['b']*t) if t else None,avg1=integr(b,A0,1),avg5=integr(b,A0,5)/5)
def threshold(fn,a,b):
 if fn(a)*fn(b)<0:return root(fn,a,b)
def combined():
 cases={'pooled':(None,1),'interpretive readiness':(0.,0.),'shared readiness':(.5,0.),
        'technical readiness':(1.,0.),'technical r=.1':(1.,.1),'technical r=1':(1.,1.)}
 rows=[];sw=[];comp=[]
 for name,(psi,r) in cases.items():
  def A(q):return q if psi==None else task(q,psi)
  sc={**named,'SF':replace(F,x=1),'avoid':replace(F,c=1.5),'minimum':replace(F,c=1.5,floor=.4),
    'minimum_routine':replace(D,floor=.4),'floorOnly':replace(D,lam=1,floor=.4,c=1.5),
    'holdHighCost':replace(I,c=1.5),'assistedHighCost':replace(F,x=1,c=1.5)}
  vals={tag:state(A(a),r) for tag,a in sc.items()}
  for tag,s in vals.items():
   rows.append(dict(case=name,regime=tag,**asdict(A(sc[tag])),r=r,**{key:v for key,v in s.items() if key!='w'},effective_w=s['w'],vs_H=s['R']-vals['H']['R'],vs_D=s['R']-vals['D']['R']))
  for ref,new in [('H','F'),('H','D'),('H','M'),('H','avoid'),('H','minimum'),('D','F'),('D','avoid'),('D','minimum'),('D','H'),('F','H'),('S','D'),('S','SF')]:
   sw.append(dict(case=name,start=ref,end=new,**switch(vals[ref],vals[new])))
  for key in ('D','F','M','avoid','minimum'):
   for A0 in (0.,1.,vals['H']['A'],8.):
    for T in (.25,.5,1,2,5,10,20):
     ga=integr(vals[key],A0,T);gb=integr(vals['H'],A0,T)
     comp.append(dict(case=name,new=key,initial_stock=A0,T=T,avg_new=ga/T,avg_hold=gb/T,log_ratio_per_baseline=ga-gb))
 save('cases',rows);save('switches',sw);save('matched_delays',comp)
def experiments():
 # (1) exact conditional review crossings in the supported delegation case.
 # High c pins the lower bound for any fixed n; verify that below.
 out=[];profiles=[];limits=[]
 for psi in [None,0.,.5,.8,.9,1.]:
  for r in ([1.] if psi==None else [0.,.1,.5,1.]):
   q=F if psi==None else task(F,psi)
   for xi,dp in product([0.,.1],[0.,2.5,10.]):
    def fixed(n):
     z=state(replace(q,c=4.,floor=n),r,xi=xi,dp=dp)
     assert abs(z['n']-n)<1e-9
     return z
    ref=state(H,r,xi=xi,dp=dp)
    def cut(v):
     return threshold(lambda n:fixed(n)[v]-ref[v],0.,.999)
    out.append(dict(psi=psi,r=r,xi=xi,dp=dp,n_A=cut('A'),n_y=cut('y'),n_R=cut('R'),gap_at_zero=fixed(0)['R']-ref['R'],gap_high=fixed(.999)['R']-ref['R']))
    if xi==.1 and dp==2.5 and r==(1 if psi==None else 0):
     for n in np.linspace(0,.96,193):
      profiles.append(dict(spec='pooled' if psi==None else str(psi),**fixed(n)))
 save('review_boundaries',out);save('conditional_review',profiles)
 # (2) map from choice primitives to realized review
 for psi in [None,.5,1.]:
  for c,f,l in product([0.,.5,1.,1.5,2.],[0.,.2,.4],np.linspace(0.,1.,101)):
   q=replace(F if psi==None else task(F,psi),c=c,floor=f,lam=l)
   limits.append(dict(psi=psi,c=c,floor=f,lam=l,**state(q,0)))
 save('loading_response',limits)
 cuts=[]
 for key,q in dict(routine=D,reward=M,high=F,optional=replace(F,c=1.5),required=replace(F,c=1.5,floor=.4)).items():
  for dp,xi in product([0.,2.5,10.],[0.,.1]):
   def gap(psi,r):
    return state(task(q,psi),r,dp=dp,xi=xi)['R']-state(H,dp=dp,xi=xi)['R']
   cuts.append(dict(regime=key,dp=dp,xi=xi,psi_root_r0=threshold(lambda psi:gap(psi,0),0,1),
       r_root_psi1=threshold(lambda r:gap(1,r),0,1),gap_psi1_r0=gap(1,0),gap_psi1_r1=gap(1,1),gap_psi0_r0=gap(0,0)))
 save('task_boundaries',cuts)
 # (3) matched structural designs: compare both with independent H and with D.
 rows=[]
 for B,zeta,w,psi,r,dp,xi in product([.5,1.,2.],[0.,.9],[0.,.5,.8],[0.,.5,1.],[0.,.1,1.],[0.,2.5,10.],[0.,.1]):
  def s(a,**kw):return state(task(a,psi,w=w,B=B,zeta=zeta,**kw),r,dp,xi)
  ref=s(H);routine=s(D)
  for name,u in [('routine',routine),('reward',s(M)),('high',s(F)),('optional',s(F,c=1.5)),('required',s(F,c=1.5,floor=.4*B))]:
   def rel(h):
    da=u['A']-h['A'];dy=u['y']-h['y']
    if abs(da)<1e-10 and abs(dy)<1e-10:return 'same'
    return 'up' if da<=1e-10 and dy>=-1e-10 else 'down' if da>=-1e-10 and dy<=1e-10 else 'mixed'
   rows.append(dict(B=B,zeta=zeta,w_input=w,psi=psi,r=r,dp=dp,xi=xi,regime=name,n=u['n'],A=u['A'],y=u['y'],R=u['R'],H=ref['R'],D=routine['R'],order_H=rel(ref),order_D=rel(routine),vs_H=u['R']-ref['R'],vs_D=u['R']-routine['R']))
 d=save('paired_grid',rows)
 def report(t,subset):
  for name,g in t.groupby('regime'):
   for comp in ['H','D']:
    gaps=g['vs_'+comp];orders=g['order_'+comp]
    yield dict(domain=subset,regime=name,ref=comp,N=len(gaps),positive=sum(gaps>1e-9),negative=sum(gaps< -1e-9),
     aligned_up=sum(orders=='up'),aligned_down=sum(orders=='down'),opposed=sum(orders=='mixed'),same=sum(orders=='same'),low=gaps.min(),high=gaps.max())
 base=d.query("B==1 and zeta==0 and dp==2.5 and xi==.1")
 save('grid_summary',list(report(d,'full'))+list(report(base,'reference'))+list(report(d[d.zeta==0],'no complementarity'))+list(report(d.query("xi==.1 and dp==2.5"),'original buffer and erosion')))
 # (4) alternative functional forms & scaling 
 rows=[]
 for psi,r,scale,cap,alt,k,beta,xi in product([0.,.5,1.],[0.,.1,1.],[False,True],[False,True],[False,True],[0.,.25,.75],[0.,1.],[0.,.1]):
  def st(a):return state(task(a,psi),r,xi=xi,k=k,beta=beta,scale=scale,cap=cap,alt=alt)['R']
  rows.append(dict(psi=psi,r=r,scale=scale,cap=cap,alt=alt,k=k,beta=beta,xi=xi,H=st(H),D=st(D),F=st(F),optional=st(replace(F,c=1.5)),required=st(replace(F,c=1.5,floor=.4))))
 save('forms',rows)
def response_tests():
 # Alternative anticipated burden C(n) = c*lambda*n, or quadratic with same slope at n_F(no cost).
 # At the optimum a convex charge is equivalent to its tangent there.
 rows=[];cuts=[];curves=[]
 for name,psi,r in [('pooled',None,1.),('shared',.5,0.),('technical',1.,0.),('technical10',1.,.1)]:
  q=F if psi is None else task(F,psi)
  d=state(replace(q,gamma=0,lam=0),r)
  m=state(replace(q,lam=0),r)
  def at(c,floor=0.):return state(replace(q,c=c,floor=floor),r)
  def nonlinear(c,floor=0.):
   den=m['n']
   charge=root(lambda v:v-c*at(v,floor)['n']/den,0,2*c) if c>0 else 0.
   return at(charge,floor)
  for tag,fn in [('linear',at),('quadratic',nonlinear)]:
   top=3. if tag=='linear' else 40.
   nparity=1.6/(1+d['n'])*(1 if tag=='linear' else m['n']/d['n'])
   assert abs(fn(nparity)['n']-d['n'])<1.e-8
   cuts.append(dict(model=name,charge=tag,monitoring_parity=nparity,
    rate_parity_vs_D=threshold(lambda c:fn(c)['R']-d['R'],0,top),
    rate_parity_vs_M=threshold(lambda c:fn(c)['R']-m['R'],0,top),
    rate_parity_vs_H=threshold(lambda c:fn(c)['R']-state(H)['R'],0,top)))
   for c,f in product([0.,.5,1.,1.5,1.75,2.,3.],[0.,.2,.4]):
    val=fn(c,f)
    rows.append(dict(model=name,charge=tag,c=c,floor=f,**val,R_D=d['R'],M=m['R'],gap_D=val['R']-d['R'],gap_M=val['R']-m['R']))
  for c in np.linspace(0,2.2,221):
   curves.append(dict(model=name,c=c,linear=at(c)['R'],quadratic=nonlinear(c)['R'],floor=at(c,.4)['R'],n=at(c)['n'],D=d['R'],M=m['R']))
 save('costs',rows);save('cost_boundaries',cuts);save('curves',curves)
 # Optional vs required, and positive-weight counterexample to the within-service ordering
 d=pd.read_csv(OUT/'paired_grid.csv')
 keys=['B','zeta','w_input','psi','r','dp','xi']
 j=d[d.regime=='required'].merge(d[d.regime=='optional'],on=keys,suffixes=('_required','_optional'),validate='one_to_one')
 j['floor_effect']=j.R_required-j.R_optional
 save('minimum_effect',j)
 rows=[]
 for beta,xi,a in product([0.,.02,.05,.1,1.],[0.,.1],[D,F]):
  z=state(task(a,1.,B=2.,zeta=.9),0,dp=10.,xi=xi,beta=beta)
  rows.append(dict(beta=beta,xi=xi,regime='D' if a==D else 'F',**z))
 save('weak_pressure',rows)
 # Break-even surface for T (technical), no fixed barrier on psi or r
 rows=[]
 for ps in np.linspace(0.,1.,101):
  for key,q in dict(D=D,F=F,optional=replace(F,c=1.5),required=replace(F,c=1.5,floor=.4)).items():
   def gap(r):return state(task(q,ps),r)['R']-state(H)['R']
   rows.append(dict(psi=ps,regime=key,r_star=threshold(gap,0.,1.),gap_low=gap(0.),gap_high=gap(1.)))
 save('boundary_curve',rows)
def gradual():
 # Adaptation at speed j; flow, n and h move together. Provider support jumps on arrival,
 # alternative: it ramps with effort. Test optional switches only.
 rows=[]
 for psi,r in [(None,1.),(.5,0.),(1.,0.),(1.,.1)]:
  for code,q in [('D',D),('F',F),('avoid',replace(F,c=1.5))]:
   for ramp,js in product([False,True],[.25,1.,4.]):
    a=state(H);b=state(q if psi==None else task(q,psi),r)
    def dyn(t,V,calc=False):
     wt=-expm1(-js*t)
     def lerp(k):return a[k]+(b[k]-a[k])*wt
     v=.5+1.5*q.lam*lerp('n')
     D0=2.5*(lerp('h')+(wt if ramp else 1.))
     y=v/(.5+D0)
     R=(1+y*y)*(1-.75*V[0]/(1+V[0]))
     if calc:return R-a['R']
     return 1.5*lerp('flow')-(.2+.1*v)*V[0], R-a['R']
    sol=solve_ivp(dyn,(0.,160.),[a['A'],0.],rtol=1.e-10,atol=1.e-12,dense_output=True,max_step=.35)
    assert sol.success and abs(sol.y[0,-1]-b['A'])<1e-7
    def diff(t):return dyn(t,sol.sol(t),True)
    def area(t):return sol.sol(t)[1]
    def times(fn):
     grid=np.r_[np.geomspace(.00001,.09,80),np.linspace(.1,160.,1100)]
     vals=np.array([fn(t) for t in grid])
     return [root(fn,grid[i],grid[i+1]) for i in np.where(vals[1:]*vals[:-1]<0)[0]]
    x=times(diff);y=times(area)
    rows.append(dict(psi=psi,r=r,regime=code,ramp_buffer=ramp,speed=js,initial_gap=diff(0.),early_gap=diff(.05),final_gap=diff(160.),n_cross=len(x),first=x[0] if x else None,last=x[-1] if x else None,cumulative_crossings=len(y),cumulative_last=y[-1] if y else None))
 save('gradual',rows)
def isolation():
 # Reverse only control, then only consequences, under matched inputs.
 rows=[]
 for B,zeta,w,psi,r,dp,xi in product([.5,1.,2.],[0.,.9],[0.,.5,.8],[0.,.5,1.],[0.,.1,1.],[0.,2.5,10.],[0.,.1]):
  def st(a):return state(task(a,psi,w=w,B=B,zeta=zeta),r,dp,xi)
  h,s,d,m,f,op,mn,sf=[st(a) for a in (H,S,D,M,F,replace(F,c=1.5),replace(F,c=1.5,floor=.4*B),replace(F,x=1))]
  rows.append(dict(B=B,zeta=zeta,w_input=w,psi=psi,r=r,dp=dp,xi=xi,
    H=h['R'],S=s['R'],D=d['R'],M=m['R'],F=f['R'],SF=sf['R'],optional=op['R'],minimum=mn['R'],
    assistance=s['R']-h['R'],authority_routine=d['R']-s['R'],authority_high=f['R']-sf['R'],
    reward=m['R']-d['R'],consequences=f['R']-m['R'],consequences_optional=op['R']-m['R'],consequences_minimum=mn['R']-m['R'],
    interaction=f['R']-sf['R']-d['R']+s['R'],review_independent=sf['R']-s['R'],
    review_delegated=f['R']-d['R'],n_D=d['n'],n_optional=op['n'],n_minimum=mn['n'],n_high=f['n']))
 d=save('isolated_features',rows)
 assert (d.consequences>0).all()
 for mode in ['high','optional','minimum']:
  z=d[(d.zeta==0)&(d['n_'+mode]>=d.n_D-1e-10)]
  assert (z[{'high':'F'}.get(mode,mode)]>=z.D-1e-10).all()
 summaries=[]
 for name,y in [('all',d),('reference',d.query('B==1 and dp==2.5 and xi==.1 and zeta==0')),('no complementarity',d.query('zeta==0'))]:
  for k in d.columns[15:25]:
   v=y[k]; summaries.append(dict(subset=name,contrast=k,N=len(v),positive=sum(v>1.e-9),negative=sum(v< -1.e-9),low=min(v),high=max(v)))
 save('isolated_counts',summaries)
def verify():
 # SLSQP directly solves the unprofiled allocation. Include corners, nonlinear costs and complementary cases.
 rng=np.random.default_rng(71117);objerr=[];xerr=[];tags=[]
 for i in range(288):
  a=P(i%2,(i//2)%2,float(rng.uniform(0,1)),float(rng.uniform(.1,1)),i%3!=0,float(rng.uniform()),float(rng.uniform(.15,.9)),
    float(rng.uniform(0,2.8)),0.,float(rng.uniform(.3,2.3)),float(rng.uniform(0,.95)))
  if i%4:a=replace(a,floor=float(rng.uniform(.02,.67)*a.B))
  w,O,I,e,g=a.coeff()
  curved=i%5==0
  den=max(1.e-3,solve(replace(a,c=0.))['n'])
  if curved:
   f=lambda t:t-a.c*solve(replace(a,c=t))['n']/den
   t=root(f,0,a.c*max(a.B/den,1)+1)
   s=solve(replace(a,c=t))
  else:s=solve(a)
  def objective(z):
   h,n=z[:2];m=z[2] if a.split else w*h
   charge=a.lam*a.c*(n*n/(2*den) if curved else n)
   return log((1+a.B)/max(1e-9,1+a.B-h-n))+.25*(h*h+n*n)-e*h*n+2*(O*exp(-2*m/w)+I*exp(-2*(h-m)/(1-w)))-g*log1p(n)+charge
  con=[dict(type='ineq',fun=lambda z:a.B-z[0]-z[1])]
  x=[(a.B-a.floor)*.4,a.floor+.2*(a.B-a.floor)]
  target=[s['h'],s['n']];bounds=[(0,a.B),(a.floor,a.B)]
  if a.split:
   con.append(dict(type='ineq',fun=lambda z:z[0]-z[2]))
   x.append(x[0]*w);bounds.append((0,a.B));target.append(s['m'])
  sol=minimize(objective,x,method='SLSQP',bounds=bounds,constraints=con,options=dict(ftol=1.e-12,maxiter=500))
  assert sol.success,sol.message
  objerr.append(abs(objective(target)-sol.fun));xerr.append(max(abs(sol.x-target)))
  tags.append([s['n']<=a.floor+1e-9,s['n']+s['h']>a.B-1e-9,s['u']<1e-9 or s['m']<1e-9])
 assert max(objerr)<1e-8 and max(xerr)<1.e-5
 ref=np.array([[.787,.037,4.722,.5,.397],[.233,.767,.958,1.650,.767],[.371,.169,2.228,.5,.490],[.587,.413,2.821,1.120,.591],[.662,.079,3.972,.5,.405],[.233,.767,1.399,.5,.574]])
 calc=np.array([[state(t)[k] for k in ('h','n','A','v','R')] for t in named.values()])
 assert np.array_equal(np.round(calc,3),ref)
 checks=[]
 for k,b,xi in [(.75,1,.1),(0,1,.1),(.75,0,.1),(.75,0,0),(0,0,0)]:
  checks.append([state(t,k=k,beta=b,xi=xi)['R'] for t in [H,D,F]])
 assert np.array_equal(np.round(checks,3),[[.397,.490,.767],[1.041,1.016,1.212],[.381,.482,.633],[.359,.448,.523],[1.,1.,1.]])
 errs=[]
 for i in range(100):
  u=state(task(replace(F,c=rng.uniform(0,2.)),rng.uniform()),rng.uniform())
  start=rng.uniform(0.,10.);T=10**rng.uniform(-3,2)
  errs.append(abs(integr(u,start,T)-quad(lambda t: rate(u,start,t),0,T,epsabs=1.e-12,epsrel=1.e-12)[0]))
 assert max(errs)<1.e-9
 v=dict(table3_cells=30,B3_cells=15,optimizer_checks=len(xerr),max_effort_error=float(max(xerr)),max_cost_error=float(max(objerr)),active_floor_binding_budget_and_zero_task=np.sum(tags,axis=0).tolist(),integral_checks=len(errs),max_integral_error=float(max(errs)))
 print(v)
 (OUT/'verification.json').write_text(json.dumps(v,indent=2))
def continuous():
 # Resolve the 0.5 to 1 jump in the share of transfer readiness attached to technical work.
 # Evaluate every combination at a spacing of .01; keep the first sign change and the count.
 rows=[]
 for B,zeta,w,r,dp,xi in product([.5,1.,2.],[0.,.9],[0.,.5,.8],[0.,.1,1.],[0.,2.5,10.],[0.,.1]):
  def gap(ps):
   def ev(a):return state(task(a,ps,w=w,B=B,zeta=zeta),r,dp,xi)['R']
   return ev(F)-ev(H)
  xs=np.linspace(0.,1.,101);ys=np.array([gap(v) for v in xs])
  ii=np.where(ys[1:]*ys[:-1]<0)[0]
  rows.append(dict(B=B,zeta=zeta,w_input=w,r=r,dp=dp,xi=xi,n_roots=len(ii),
    first=root(gap,xs[ii[0]],xs[ii[0]+1]) if len(ii) else None,min_gap=min(ys),at_1=ys[-1]))
 save('readiness_scan',rows)
if __name__=='__main__':
 combined();experiments();response_tests();gradual();isolation();verify();continuous()

