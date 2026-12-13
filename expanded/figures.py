from model import *
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9.5,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'lines.linewidth':1.9,'legend.frameon':False})
def fig():
 f,ax=plt.subplots(1,2,figsize=(9.3,3.55))
 for a in ax:
  a.grid(axis='y',lw=.6,c='.88');a.set_axisbelow(True)
 return f,ax
def savefig(f,n):
 f.tight_layout(w_pad=1.75,pad=.65)
 f.savefig(OUT/(n+'.pdf'));f.savefig(OUT/(n+'.png'),dpi=360)
 plt.close(f)
f,(a,b)=fig()
a.set_title('A    Same service, different review costs',loc='left',weight='bold',fontsize=10.3)
t=pd.read_csv(OUT/'curves.csv').query("model=='shared'")
for col,lab,ls,c in [('linear','Linear','-','k'),('quadratic','Rising marginal cost','--','.32'),('floor','Linear, minimum 0.4','-.','.18')]:
 a.plot(t.c,t[col],ls=ls,label=lab,c=c)
a.axhline(t.D.iloc[0],lw=1.4,ls=':',c='k',label='Routine delegation')
a.set(xlabel='Cost coefficient',ylabel='Normalized rate',xlim=(0,2.2),ylim=(.41,.685))
a.legend(loc='upper center',bbox_to_anchor=(.5,-.235),ncol=2,fontsize=8.2,columnspacing=1.1)
b.set_title('B    Which activities sustain understanding?',loc='left',weight='bold',fontsize=10.3)
for q,lab,ls,c in [(D,'Routine','-','k'),(replace(F,c=1.5),'Optional','--','.35'),(replace(F,c=1.5,floor=.4),'Minimum 0.4','-.','.2')]:
 r=np.linspace(0,.2,151);b.plot(r,[state(task(q),x)['R'] for x in r],ls=ls,c=c,label=lab)
b.axhline(state(H)['R'],ls=':',c='k',lw=1.5,label='Independent')
b.set(xlabel='Technical contribution per unit relative to interpretation',ylabel='Normalized rate',xlim=(0,.2),ylim=(.35,.525))
b.set_xticks([0,.05,.1,.15,.2])
b.legend(loc='upper center',bbox_to_anchor=(.5,-.235),ncol=2,fontsize=8.2,columnspacing=1.4)
savefig(f,'review')
# Figure 4: both panels use time elapsed since the switch.
f,axes=plt.subplots(1,2,figsize=(9.6,4.02),sharey=True)
f.subplots_adjust(left=.080,right=.986,bottom=.31,top=.877,wspace=.12)
h=state(H)
records=pd.read_csv(OUT/'switches.csv')
series=[(D,'Pooled','-','k','o'),(task(D,.5),'Shared readiness','--','.16','s'),(task(D),'Technical readiness','-.','.26',None)]
for j,ax in enumerate(axes):
 ax.set_title(['A    Rate at time $t$','B    Average rate from the switch to $t$'][j],loc='left',weight='bold',fontsize=11.6,pad=10)
 ax.set(xlim=(0,6),ylim=(.358,.46),xticks=range(7),yticks=np.arange(.36,.461,.02))
 ax.tick_params(labelsize=10.5)
 ax.grid(axis='y',lw=.65,c='.89')
 ax.set_axisbelow(True)
 for i,(q,label,ls,c,marker) in enumerate(series):
  u=state(q,0)
  x=np.linspace(0.,6,401)
  y=[rate(u,h['A'],t) if j==0 or t==0 else integr(u,h['A'],t)/t for t in x]
  line,=ax.plot(x,y,color=c,ls=ls,lw=1.9,label=label)
  col=['instant','cumulative'][j]
  cr=switch(h,u)[col]
  check=records[(records.start=='H') & (records.end=='D') & (records.case==label.lower())].iloc[0]
  if marker:
   assert np.isclose(cr,check[col]) and abs((rate(u,h['A'],cr) if j==0 else integr(u,h['A'],cr)/cr)-h['R'])<1.e-8
   ax.plot(cr,h['R'],marker=marker,mfc='black' if i==0 else 'white',mec='white' if i==0 else 'black',ms=10 if i==0 else 8,mew=1.35,zorder=6)
   pos=[[(.49,.425),(1.78,.369)],[(.92,.425),(2.65,.369)]][j][i]
   ax.annotate(f'{cr:.3f}',(cr,h['R']),xytext=pos,ha='center',va='center',fontsize=10.5,weight='bold',bbox=dict(fc='white',ec='none',pad=1.3),arrowprops=dict(arrowstyle='-',lw=1,color='.18',shrinkB=5,shrinkA=2),zorder=5)
  else:assert pd.isna(check[col])
 ax.axhline(h['R'],ls=':',lw=1.8,c='k',label='Independent holding')
axes[0].set_ylabel('Normalized discount rate',fontsize=11)
f.supxlabel('Time since the switch, $t$ (model units)',fontsize=11.5,y=.15)
from matplotlib.lines import Line2D
hs=[Line2D([],[],color=c,ls=ls,lw=1.9,marker=m,ms=7,mec='k',mfc='k' if i==0 else 'white',mew=1.2,label=label) for i,(_,label,ls,c,m) in enumerate(series)]
hs.append(Line2D([],[],color='black',ls=':',lw=1.8,label='Independent holding'))
f.legend(handles=hs,loc='lower center',ncol=4,handlelength=3.1,columnspacing=1.55,handletextpad=.7,fontsize=10.3,bbox_to_anchor=(.5,.0))
f.savefig(OUT/'timing.png',dpi=600)
f.savefig(OUT/'timing.pdf')
plt.close(f)