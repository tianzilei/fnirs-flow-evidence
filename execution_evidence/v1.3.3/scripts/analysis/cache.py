from base import *
import time,sys
from fnirs_flow.execution.engine import RunContext
from fnirs_flow.execution.service import ExecutionService
from fnirs_flow.settings import Settings
import mne
mne.set_log_level('ERROR')
plan=read(S/'plan.json')
dags={k:read(S/'branches'/k/'execution_dag.json') for k in ['main','joint']}
def one(p,branch,enabled,cache):
    sub=p.parents[1].name
    id=sub+'_task-tapping'
    ctx=RunContext(run_id=id,subject=sub[4:],task='tapping',data_path=str(p),events_path=str(p.with_name(id+'_events.tsv')))
    svc=ExecutionService(runtime_settings=Settings(preprocessing_cache=enabled),preprocessing_cache_project=cache)
    out=cache/('on' if enabled else 'off')/branch
    start=time.perf_counter()
    r=svc._execute_run(ctx,plan,dags[branch],out)
    elapsed=time.perf_counter()-start
    assert r.status=='completed',str(r.model_dump())[:300]
    stat={a.atom_id:a.provenance['preprocessing_cache']['status'] for a in r.atom_results if 'preprocessing_cache' in a.provenance}
    csvs=list(out.rglob('*channel_results.csv'))
    if not csvs:
        print([a.output_handles.keys() for a in r.atom_results],list(out.rglob('*'))[:3]);print(str(r.model_dump())[-700:])
    assert len(csvs)==1
    exact=sha(csvs[0])==sha(S/'branches'/branch/(id+'_channel_results.csv'))
    assert exact,(csvs[0],branch)
    return dict(subject=sub,branch=branch,cache=enabled,seconds=elapsed,hits=list(stat.values()).count('hit'),misses=list(stat.values()).count('miss'),exact=exact,nodes=json.dumps(stat))
paths=sorted(T.glob('sub-0[1-5]/nirs/*_task-tapping_nirs.snirf'))
assert len(paths)==5
with tempfile.TemporaryDirectory(dir=W) as wd:
    for b in dags: print('warmup',one(paths[0],b,True,Path(wd)),flush=True)
if '--pilot' in sys.argv:sys.exit(0)
records=[]
for i in range(4):
    for j,p in enumerate(paths):
        with tempfile.TemporaryDirectory(dir=W) as wd:
            for enabled in ([False,True] if (i+j)%2==0 else [True,False]):
                for b in dags:
                    rec=dict(round=i+1,position=len(records)+1,**one(p,b,enabled,Path(wd)))
                    records.append(rec);print(rec,flush=True)
    csvout(S/'cache_timing.csv',records)
t=pd.DataFrame(records)
m=t.groupby(['round','cache','branch']).seconds.sum().unstack().reset_index()
m['total']=m.main+m.joint
csvout(B/'S12_cache.csv',m)
print(m)
