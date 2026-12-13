import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
from model import P,replace,solve,D
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'legend.frameon':False})
fig,ax=plt.subplots(figsize=(8.8,4.6))
ax.set(xlim=(0,100),ylim=(0,50));ax.axis('off')
def box(x,y,w,h,t,dark=False):
 ax.add_patch(Rectangle((x-w/2,y-h/2),w,h,edgecolor='.16',lw=1,facecolor='.21' if dark else '.98',zorder=4))
 ax.text(x,y,t,fontsize=10.2,linespacing=1.26,ha='center',va='center',color='white' if dark else '.08',zorder=5)
def line(ps,style='-',arrow=True):
 ax.plot(*zip(*ps),ls=style,color='.15',lw=1.,zorder=2)
 if arrow:ax.annotate('',xy=ps[-1],xytext=ps[-2],arrowprops=dict(arrowstyle='-|>',lw=1.05,color='.15',shrinkB=.4,shrinkA=0),zorder=3)
box(18,45,30,8,'Transfer authority and\noperational assistance')
box(50,45,29,8,'Reward for monitoring\nfinancial performance')
box(82,45,30,8,'Review obligations and\nexpected response costs')
for x in (18,50,82):line([(x,41),(x,38),(min(70,max(30,x)),38),(min(70,max(30,x)),35.5)])
box(50,31.5,64,8,'Allocation of attention\nTechnical practice, interpretation, and financial monitoring',True)
for x in (18,50,82):
 u=min(max(29,x),71);line([(u,27.5),(u,24.5),(x,24.5),(x,21.5)])
box(18,17,27,9,'Capacity to manage\ndecision pressure')
box(50,17,28,9,'Understanding of\nfuture uses of savings')
box(82,17,27,9,'Demands to reconsider\nthe position')
line([(68.5,17),(64,17)])
line([(6,41),(1.7,41),(1.7,17),(4.5,17)],'--')
line([(94,41),(98.4,41),(98.4,17),(95.5,17)],'--')
for x in (18,50,82):
 u=min(max(29,x),71);line([(x,12.5),(x,10.5),(u,10.5),(u,8.5)])
box(50,4.5,66,8,'Effective discounting\nFuture uses of savings weighed against immediate demands',True)
fig.subplots_adjust(0,0,1,1);fig.savefig('flow.png',dpi=450);plt.close()
fig,axes=plt.subplots(1,2,figsize=(9,3.55))
for ax,B in zip(axes,[1.,3.]):
 ax.set_title('Attention budget = '+str(int(B)),fontsize=11)
 for z,style in [(0.,'-'),(.5,'--'),(.9,':')]:
  x=np.arange(81)*.01
  ax.plot(x,[solve(replace(D,B=B,gamma=g,zeta=z))['h'] for g in x],ls=style,color='black',lw=1.7,label=f'Complementarity = {z:g}')
 ax.set(xlim=(0,.8),xlabel='Additional monitoring incentive')
 ax.grid(axis='y',color='.9',lw=.55)
axes[0].set_ylabel('Bitcoin engagement')
fig.legend(*axes[0].get_legend_handles_labels(),loc='lower center',ncol=3,fontsize=9.4)
fig.tight_layout(rect=[0,.09,1,1])
fig.savefig('comp.png',dpi=430)

