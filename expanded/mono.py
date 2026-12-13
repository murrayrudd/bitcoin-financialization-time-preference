from model import H,F,M,state
from matplotlib import pyplot as plt
import numpy as np
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'legend.frameon':False})
from model import D
fig,axes=plt.subplots(1,2,figsize=(9,3.7))
for ax,k in zip(axes,[0.,.75]):
 ax.set_title('A   No weight on understanding' if not k else 'B   Reference weight on understanding',fontsize=11,loc='left')
 x=np.linspace(0,10,201)
 if not k:
  ins=ax.inset_axes([.37,.44,.59,.50])
  ins.set(xlim=(0,10),ylim=(-.05,.10),xticks=[0,5,10],yticks=[-.05,0,.05,.10])
  ins.tick_params(labelsize=8);ins.axhline(0,lw=.7,color='.6');ins.spines[['top','right']].set_visible(True)
 for arm,style,label in [(F,'-','Consequential service'),(D,'--','Routine delegation'),(M,'-.','Review without added pressure')]:
  y=[state(arm,k=k,dp=i)['R']-state(H,k=k)['R'] for i in x]
  ax.plot(x,y,color='.07',ls=style,lw=1.65,label=label)
  if not k:ins.plot(x,y,color='.07',ls=style,lw=1.3)
 ax.axvline(2.5,lw=1,ls=':',color='.4');ax.axhline(0,lw=.7,color='.6')
 ax.set(xlim=(0,10),xticks=[0,2.5,5,7.5,10],xlabel=r'Provider pressure relief, $d_p$',ylim=(-.11,2.45 if not k else 1.8))
axes[0].set_ylabel('Rate difference from holding')
fig.legend(*axes[0].get_legend_handles_labels(),loc='lower center',ncol=3,fontsize=9.5,handlelength=3.25)
fig.subplots_adjust(left=.085,right=.99,bottom=.28,top=.87,wspace=.23)
fig.savefig('relief.png',dpi=410)
