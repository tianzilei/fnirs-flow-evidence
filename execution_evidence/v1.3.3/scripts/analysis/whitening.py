from base import *
import statsmodels.api as sm
from types import SimpleNamespace
from test_mne_glm_noise_model import _design,_ar1_noise
from fnirs_flow.adapters.mne_nirs_analysis import channel_output,estimate_contrast,first_level_glm
n=400
design=_design(n)
x=np.column_stack((design['design_matrix'],np.cos(np.arange(n)/17)))
design.update(design_matrix=x,regressor_names=['constant','task','control'],conditions=['task','control'])
y=x@np.array([.5,1.,.1])+_ar1_noise(n,.7,seed=28)
signals=np.vstack([y*1e-6,y*1e6])
fit=first_level_glm(SimpleNamespace(get_data=lambda:signals),design,noise_model='ar1')
ct=channel_output(estimate_contrast(fit,[dict(name='difference',weights=[1,-1])]))['channels']
rows=[]
for i,(data,rho) in enumerate(zip(signals,fit['ar1_rho'])):
    s=(1-rho**2)**.5
    ref=sm.OLS(np.r_[s*data[0],data[1:]-rho*data[:-1]],np.vstack([s*x[0],x[1:]-rho*x[:-1]])).fit().t_test([0,1,-1])
    for k,v in zip(['beta','standard_error','t_statistic','p_value'],[ref.effect,ref.sd,ref.tvalue,ref.pvalue]):
        val=ct[i]['difference_'+k];v=np.asarray(v).item()
        rows.append(dict(scale=[1e-6,1e6][i],rho=rho,measure=k,flow=val,statsmodels=v,relative_error=abs(val-v)/abs(v)))
assert abs(np.diff(fit['ar1_rho'])[0])<1e-12 and max(r['relative_error'] for r in rows)<1e-9
csvout(B/'S3_synthetic.csv',rows)
