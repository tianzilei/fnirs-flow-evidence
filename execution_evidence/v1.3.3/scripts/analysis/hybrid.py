from base import *
import mne,sys,subprocess
from standalone_mne_nirs import fit_record
from unittest.mock import patch
from fnirs_flow.execution.backend_worker_router import encode_value,decode_value
subprocess.run([os.environ['C'],Path(__file__).with_name('ced_od.py')],check=True,env=dict(os.environ,PYTHONPATH=str(R)))
measure=[]; stats=[]
mne.set_log_level('ERROR')
for p in paths:
    subject=p.parents[1].name
    o=np.load(W/'od'/(subject+'.npz'))
    def od(raw):
        ref=mne.preprocessing.nirs.optical_density(raw)
        order=list(o['channels'])
        assert set(ref.ch_names)==set(order) and np.allclose(raw.times,o['times'],atol=1e-7,rtol=0)
        y=o['data'][[order.index(k) for k in ref.ch_names]]
        values=decode_value(encode_value(y))
        assert np.isfinite(values).all() and np.array_equal(values,y)
        stats.append(dict(subject=subject,samples=len(raw.times),maximum_abs_OD=np.abs(values-ref.get_data()).max(),OD_rmse=np.mean((values-ref.get_data())**2)**.5))
        # Only the channel metadata come from MNE here. All OD samples are replaced.
        ref._data[:]=values
        return ref
    with patch('standalone_mne_nirs.optical_density',od):
        df,desc=fit_record(T,subject)
    measure.append(df)
h=pd.concat(measure)
x=pd.read_csv(S/'independent/recording_contrasts.csv',float_precision='round_trip')
q=x.merge(h,on=['recording','channel_index','channel_name'],validate='1:1',suffixes=('_mne','_hybrid'))
assert len(q)==280
q['difference']=q.contrast_beta_hybrid-q.contrast_beta_mne
csvout(S/'hybrid.csv',q);csvout(S/'od_comparison.csv',stats)
dump(S/'backend_versions.json',dict(worker=read(W/'od/version.json'),host=dict(mne=mne.__version__,pid=os.getpid(),python=sys.version)))
print(stats,q.difference.abs().max())
