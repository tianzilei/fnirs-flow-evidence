from base import *
import mne
from fnirs_flow.adapters.mne_nirs_preprocessing import scalp_coupling_index
from concurrent.futures import ProcessPoolExecutor
mne.set_log_level('ERROR')
def inspect(job):
    rid,rel,crop=job
    path=DS/rel
    raw=mne.io.read_raw_snirf(path,preload=True,verbose='ERROR')
    x=raw.get_data()
    row=dict(run_id=rid,nan_samples=np.any(np.isnan(x),axis=0).sum(),nan_start=np.isnan(x[:,0]).sum(),nonfinite_after_first=(~np.isfinite(x[:,1:])).sum())
    for mode in ('initial','adjusted'):
        if mode=='adjusted' and crop:raw.crop(tmin=raw.times[1])
        if mode=='initial' or crop:
            od=mne.preprocessing.nirs.optical_density(raw,verbose='ERROR')
            invalid=(~np.isfinite(od.get_data())).any(axis=1).sum()
            sci=scalp_coupling_index(od,.5,2.5)
        row[mode+'_invalid_OD']=invalid
        for c in [.5,.6,.7,.8,.9]:row[mode+'_'+str(c)]=int((sci>=c).sum())
    return row
if __name__=='__main__':
    q=pd.read_csv(S/'ds007738/paired_runs.csv')
    inv=pd.read_csv(S/'ds007738_inventory.csv')
    jobs=[(v.run_id,inv.loc[inv.snirf_path.str.endswith('/'+v.run_id+'_nirs.snirf'),'snirf_path'].item(),v.crop) for v in q.itertuples() if v.adjusted!='data_invalid']
    with ProcessPoolExecutor(3) as pool:panel=pd.DataFrame(pool.map(inspect,jobs))
    assert len(panel)==222
    csvout(S/'ds007738/band_0.5_2.5.csv',panel)
    tab=pd.read_csv(B/'S9_thresholds.csv')
    tab['wide_band_pass']=[(panel[v.arm+'_'+str(v.cutoff)]>=567).sum() for v in tab.itertuples()]
    csvout(B/'S9_thresholds.csv',tab)
    print(tab);print(panel[['nan_start','nonfinite_after_first','initial_invalid_OD','adjusted_invalid_OD']].value_counts().head(15))
