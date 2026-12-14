"""Write Cedalion OD as explicit keyed, dimensionless arrays. Run under a second interpreter."""
from pathlib import Path
import os,numpy as np,sys,json,mne,importlib.metadata as im
from fnirs_flow.adapters.cedalion_adapter import CedalionAdapter
from fnirs_flow import __version__
out=Path(os.environ['A'])/'.work/od'
out.mkdir(exist_ok=True)
for p in sorted(Path(os.environ['T']).glob('sub-0[1-5]/nirs/*_task-tapping_nirs.snirf')):
    a=CedalionAdapter()
    rec=a.to_optical_density(a.read_run(p),nonpositive_policy='raise')
    x=rec.get_timeseries('od').transpose('channel','wavelength','time')
    ch=[f'{s}_{d} {int(w)}' for s,d in zip(x.source.values,x.detector.values) for w in x.wavelength.values]
    assert len(set(ch))==len(ch)==56
    np.savez(out/(p.parents[1].name+'.npz'),channels=ch,times=x.time.values,data=x.data.magnitude.reshape(56,-1))
    print(p.name,x.shape,x.attrs,flush=True)
(out/'version.json').write_text(json.dumps(dict(fnirs_flow=__version__,mne=mne.__version__,cedalion=im.version('cedalion'),python=sys.version,pid=os.getpid())))
