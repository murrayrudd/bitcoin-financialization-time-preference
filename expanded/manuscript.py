"""Manuscript v5. Companion tables and checks from the versioned models."""
from model import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
DATA=Path('../model/results')
read=lambda stem:pd.read_csv(OUT/(stem+'.csv'))
g=read('minimum_effect')
s=read('isolated_features')
assert len(g)==len(s)==972 and np.allclose(g.H_required,g.H_optional)
assert np.allclose(g.n_required,.4*g.B)
a=g.vs_H_optional>0
b=g.vs_H_required>0
cross=(~a)&b
robust=(g.order_H_optional=='down')&(g.order_H_required=='up')
assert np.all(~robust|cross)
matrix=pd.crosstab(a,b).reindex(index=[False,True],columns=[False,True])
matrix.columns=['minimum_below','minimum_above']
matrix.index=['optional_below','optional_above']
assert matrix.values.tolist()==[[98,57],[0,817]]
matrix.to_csv(OUT/'table7.csv')
g.assign(crossing=cross,both_states=robust).loc[cross].to_csv(OUT/'crossings.csv',index=False)
counts={'rise':int((g.floor_effect>0).sum()),'fall':int((g.floor_effect<0).sum()),'cross':int(cross.sum()),'aligned_cross':int(robust.sum()),'D_below_optional_below_H_below_minimum':int((cross & (g.vs_D_optional>0)).sum()),'D_below_optional_below_M':int(((s.D<s.optional)&(s.optional<s.M)).sum())}
assert list(counts.values())==[953,19,57,5,53,643]
(OUT/'counts.json').write_text(json.dumps(counts,indent=2))
opt=replace(F,c=1.5)
req=replace(opt,floor=.4)
arms=dict(independent=H,routine=D,consequential=F,optional=opt,required=req)
rows=[]
for tag,arm in arms.items():
 v=state(task(arm),0)
 rows.append(dict(regime=tag,unused=1-v['h']-v['n'],**v))
t=save('table3',rows)
assert t.R.round(3).tolist()==[.397,.363,.522,.376,.417]
tests=[]
for (tag,k,xi,r) in [('reference',.75,.1,0),('no_erosion',.75,0,0),('technical_learning',.75,.1,.1)]:
 tests.append(dict(test=tag,**{name:state(task(q),r,k=k,xi=xi)['R'] for name,q in arms.items()}))
save('sensitivity',tests)
summary=read('costs').query("model=='technical' & c==1.5 & charge=='quadratic'")
assert np.allclose(summary.n,.424297,atol=1e-6)
res=read('isolated_features').query("B==1 & zeta==0 & xi==.1 & dp==2.5 & w_input==.5 & r==0")
res.to_csv(OUT/'fixed_scale.csv',index=False)
for k in [.75,.25]:
 print('Pooled ratio at k =',k,state(F,k=k)['R']/state(H,k=k)['R'])
# Effective monitoring at floor f is max(f, voluntary optimum) under the linear charge.
bounds=read('review_boundaries').query('psi==1 & r==0 & dp==2.5 & xi==.1').iloc[0]
fs=np.unique(np.r_[np.linspace(0,.5,501),t.n.iloc[3],bounds.n_y,bounds.n_R,bounds.n_A])
vals=save('floor_path',[dict(floor=f,**state(task(replace(opt,floor=f)),0)) for f in fs])
assert np.allclose(vals.n,np.maximum(fs,t.n.iloc[3]))
fig,ax=plt.subplots(1,3,figsize=(10.9,3.68))
for a,col,title,rootval in zip(ax,['y','R','A'],['A   Relative pressure','B   Effective discount rate','C   Understanding'],[bounds.n_y,bounds.n_R,bounds.n_A]):
 a.set_title(title,loc='left',fontsize=11.5,fontweight='bold',pad=10)
 y=t[col].iloc[0]
 a.plot(fs,vals[col],lw=2,color='black',label='Delegated custody')
 a.axhline(y,color='0.22',ls='--',lw=1.25,label='Independent holding')
 a.axvline(t.n.iloc[3],color='.35',ls=':',lw=1.3,label='Voluntary effort')
 a.scatter([rootval],[y],color='white',edgecolor='black',s=45,zorder=5,label='Equality with holding')
 a.annotate(f'{rootval:.3f}',xy=(rootval,y),xytext=(4,12) if col=='A' else (6,-20),textcoords='offset points',fontsize=10.7)
 a.set(xlim=(0,.5),xticks=np.arange(0,.51,.1))
 a.margins(y=.15);a.spines[['top','right']].set_visible(False)
 a.tick_params(labelsize=10)
fig.subplots_adjust(bottom=.315,wspace=.33,left=.053,right=.982,top=.866)
fig.supxlabel('Minimum monitoring effort (attention units)',fontsize=11,y=.135)
fig.legend(*ax[0].get_legend_handles_labels(),loc='lower center',frameon=False,ncol=4,fontsize=10)
for ext in ['png','pdf']:fig.savefig(OUT/('floor.'+ext),dpi=400)
plt.close(fig)
# Appendix B1: adapted from the public v0.5.1 plotting script.
SIZES=[None,(5997575/914400,2724150/914400)]
d = pd.read_csv(DATA / 'four_factor_shapley.csv')
d = d[(d.complementarity == 0) & (d.commitment_strength == .75) &
      (d.support_capacity_productivity == 2.5)]
keys = ['control_loss','monitoring_incentive','pressure_loading','operational_support']
values = d.set_index('factor').loc[keys,'contribution'].to_numpy()
assert len(d) == 4 and np.isclose(values.sum(), d.total_gap.iloc[0], rtol=0, atol=1e-12)
fig, ax = plt.subplots(figsize=SIZES[1])
fig.subplots_adjust(left=.37, right=.865, bottom=.205, top=.865)
rows = np.array([4., 3., 2., 1.])
total_row = -.25
ax.set(xlim=(-.045, .41), ylim=(-.88, 4.65))
ax.set_yticks([])
ax.set_xticks([0, .1, .2, .3, .4])
ax.set_xticklabels(['0', '0.1', '0.2', '0.3', '0.4'])
ax.xaxis.set_minor_locator(MultipleLocator(.05))
ax.tick_params(axis='x', which='major', direction='out', top=False,
               length=3.5, width=.7, pad=5, labelsize=8)
ax.tick_params(axis='x', which='minor', direction='out', top=False,
               length=2, width=.55)
for side in ('left', 'right', 'top'):
    ax.spines[side].set_visible(False)
ax.spines['bottom'].set_linewidth(.7)
ax.axvline(0, color='black', lw=.7, ls=(0, (3, 3)), zorder=1)
ax.hlines(rows, np.minimum(0, values), np.maximum(0, values),
          color='black', lw=1.0, zorder=2)
ax.plot(values, rows, linestyle='none', marker='o', markersize=5.7,
        markerfacecolor='white', markeredgecolor='black',
        markeredgewidth=1.1, zorder=3)
total = float(values.sum())
ax.hlines(total_row, 0, total, color='black', lw=1.0, zorder=2)
ax.plot(total, total_row, marker='D', markersize=5.7, linestyle='none',
        markerfacecolor='black', markeredgecolor='black', zorder=3)
ax.set_xlabel('Contribution to normalized rate difference', labelpad=8, fontsize=8.7)

# Labels and values form aligned columns, independent of marker position.
def figure_y(y):
    return fig.transFigure.inverted().transform(ax.transData.transform((0, y)))[1]

labels = ['Loss of independent control', 'Stronger monitoring rewards',
          'More consequential review', 'Operational support']
for label, row, value in zip(labels, rows, values):
    fig.text(.025, figure_y(row), label, ha='left', va='center', fontsize=8.5)
    fig.text(.975, figure_y(row), f'{value:+.3f}'.replace('-', '\N{MINUS SIGN}'),
             ha='right', va='center', fontsize=8.5)
fig.text(.025, figure_y(total_row), 'Total rate difference',
         ha='left', va='center', fontsize=8.5, weight='bold')
fig.text(.975, figure_y(total_row), f'{total:+.3f}',
         ha='right', va='center', fontsize=8.5, weight='bold')
fig.text(.025, .94, 'Institutional feature', ha='left', va='center',
         fontsize=8.6, weight='bold')
fig.text(.975, .94, r'$\Delta R$', ha='right', va='center', fontsize=9.2)
for y in (.893, figure_y(.38)):
    fig.add_artist(matplotlib.lines.Line2D(
        [.025, .975], [y, y], transform=fig.transFigure,
        color='black', lw=.55, clip_on=False))
fig.savefig(OUT/'B1.png',dpi=400)
fig.savefig(OUT/'B1.pdf')
print(counts)
