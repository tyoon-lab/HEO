from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
R=Path(__file__).resolve().parent
D=R/'data'; F=R/'figures'; F.mkdir(exist_ok=True)
p=pd.read_csv(D/'pulse_metrics.csv')
h=pd.read_csv(D/'halfcycle_capacity.csv')
S=['HEO','BM-HEO','Mg-HEO','BM-Mg-HEO']
C=dict(zip(S,['#244c78','#c76b43','#25836e','#8665a1']))
M=dict(zip(S,['o','s','^','D']))
L={s:('--' if 'BM' in s else '-') for s in S}
K={1:('#9d5527','-','o'),2:('#787878','--','s'),3:('#203f64','-.','^')}
mpl.rcParams.update({'font.family':'Liberation Sans','font.size':9,'axes.labelsize':9.5,'axes.titlesize':10,'axes.linewidth':.8,'xtick.direction':'out','ytick.direction':'out','xtick.major.size':3,'ytick.major.size':3,'legend.fontsize':8.7,'legend.frameon':False,'pdf.fonttype':42,'svg.fonttype':'none','savefig.facecolor':'white'})
pairs=[('HEO','BM-HEO','BM, Mg-free'),('Mg-HEO','BM-Mg-HEO','BM, Mg-containing'),('HEO','Mg-HEO','Mg, unmilled'),('BM-HEO','BM-Mg-HEO','Mg, ball-milled')]
def sty(ax): ax.spines[['top','right']].set_visible(False);ax.tick_params(pad=3)
def lab(ax,l,t): ax.text(0,1.07,f'({l})',transform=ax.transAxes,va='bottom',fontsize=10.5);ax.set_title(t,pad=7)
def save(fig,n):
    for ext in ['png','pdf','svg']:fig.savefig(F/f'{n}.{ext}',dpi=300)
    plt.close(fig)
p=p.query('direction=="delith"').copy()
rows=[]; pulse_rows=[]
for a,b,n in pairs:
    overlap=int(p.query('sample==@a or sample==@b').groupby(['sample','cycle']).pulse.max().min())
    for c in [1,2,3]:
        l=p.query('sample==@a and cycle==@c'); r=p.query('sample==@b and cycle==@c')
        x=l.merge(r,on='pulse',suffixes=('_ref','_treat')).sort_values('pulse')
        assert np.allclose(x.Q_full_ref,x.Q_full_treat)
        x=x.assign(contrast=n,cycle=c,Q=x.Q_full_ref,dt=x.t63_since_3s_s_treat-x.t63_since_3s_s_ref,dF300_pp=100*(x.F300_10_3500_treat-x.F300_10_3500_ref))
        pulse_rows.append(x[['contrast','cycle','pulse','Q','dt','dF300_pp','QOCV_ref','QOCV_treat']])
        y=x.query('pulse>=2'); z=y.query('pulse<=@overlap')
        hh=h.query('direction=="delith" and cycle==@c').set_index('sample').Q_total
        rows.append(dict(contrast=n,cycle=c,delta_capacity=hh[b]-hh[a],n_all=len(x),n_post_first=len(y),n_positive_dt=int((y.dt>0).sum()),mean_dt_s=y.dt.mean(),first_pulse_dt_s=x.dt.iloc[0],n_negative_dF300=int((y.dF300_pp<0).sum()),mean_dF300_pp=y.dF300_pp.mean(),common_all_cycles_last_pulse=overlap,mean_dt_common_all_cycles_s=z.dt.mean()))
m=pd.concat(pulse_rows,ignore_index=True)
u=pd.DataFrame(rows)
m.to_csv(D/'matched_delithiation_pulses.csv',index=False,float_format='%.9g')
u.to_csv(D/'matched_delithiation_summary.csv',index=False,float_format='%.9g')
bm=u.iloc[:6]
assert bm.n_post_first.sum()==214 and bm.n_positive_dt.sum()==214 and bm.n_negative_dF300.sum()==214
fig,axs=plt.subplots(2,2,figsize=(7.2,5.65))
fig.subplots_adjust(left=.12,right=.975,bottom=.105,top=.877,wspace=.34,hspace=.52)
handles=[Line2D([0],[0],color=C[s],lw=1.5,ls=L[s],marker=M[s],ms=4,label=s) for s in S]
fig.legend(handles=handles,loc='upper center',ncol=4,bbox_to_anchor=(.55,.995),columnspacing=1.5)
for ax,k,d,t in zip(axs[0],'ab',['lith','delith'],['Lithiation','Delithiation']):
    for s in S:
        x=h.query('sample==@s and direction==@d').sort_values('cycle')
        ax.plot(x.cycle,x.Q_total,color=C[s],ls=L[s],marker=M[s],lw=1.5,ms=4.5)
    lab(ax,k,t);sty(ax);ax.set_xticks([1,2,3],['C1','C2','C3']);ax.set_xlim(.8,3.2); ax.set_ylim(400,1400);ax.set_yticks(np.arange(400,1401,200));ax.set_ylabel(r'Nominal GITT charge (mAh g$^{-1}$)')
for ax,k,(_,_,n),t in zip(axs[1],'cd',pairs[:2],['BM effect: Mg-free','BM effect: Mg-containing']):
    ax.axhline(0,color='.65',lw=.8,zorder=0)
    for c in [1,2,3]:
        cc,ll,mm=K[c]
        x=m.query('contrast==@n and cycle==@c').sort_values('pulse')
        y=x.query('pulse>1'); first=x.query('pulse==1')
        ax.plot(y.Q,y.dt,c=cc,ls=ll,lw=1.45,marker=mm,ms=3,markevery=4,mew=.3,label=f'C{c}')
        ax.plot(first.Q,first.dt,c=cc,marker=mm,ms=4,mfc='white',mew=1,ls='none')
    lab(ax,k,t);sty(ax);ax.set_xlim(0,800);ax.set_xticks([0,200,400,600,800]);ax.set_ylim(-65,280);ax.set_yticks([-50,0,50,100,150,200,250]);ax.set_xlabel(r'Cumulative delithiation charge (mAh g$^{-1}$)');ax.set_ylabel(r'$\Delta t_{63}$ (s)')
    ax.legend(loc='upper center',ncol=3,handlelength=1.4,borderaxespad=.4,columnspacing=.8,fontsize=8)
save(fig,'Figure_6_revised')
fig,axs=plt.subplots(1,3,figsize=(7.2,2.95),sharex=True,sharey=True)
fig.subplots_adjust(left=.10,right=.98,bottom=.19,top=.77,wspace=.19)
fig.legend(handles=handles,loc='upper center',ncol=4,bbox_to_anchor=(.54,.995),columnspacing=1.4)
for c,ax in enumerate(axs,1):
    for s in S:
        x=p.query('cycle==@c and sample==@s').sort_values('pulse')
        ax.plot(x.Q_full,x.t63_since_3s_s/60,c=C[s],ls=L[s],marker=M[s],ms=2.4,markevery=4,lw=1.4)
    lab(ax,chr(96+c),f'C{c} delithiation');sty(ax);ax.set_xlim(0,900);ax.set_xticks([0,300,600,900]);ax.set_ylim(0,12);ax.set_xlabel(r'Charge (mAh g$^{-1}$)')
axs[0].set_ylabel(r'$t_{63}$ (min)')
save(fig,'SI_delithiation_absolute_t63')
print(u.to_string(index=False))
