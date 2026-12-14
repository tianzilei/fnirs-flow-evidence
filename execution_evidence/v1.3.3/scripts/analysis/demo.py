from base import *
from scipy import stats
from fnirs_flow.execution.batch_harmonization import harmonize_cohort
from fnirs_flow.flow.schemas import validate_flow_dict
import test_processed_hb_golden_path as gh,test_research_flow as dot
from pytest import MonkeyPatch
from inspect import getsource
def capture(func, stop, d):
    # Execute the repository's own fixture and assertions through a specified line, retaining intermediate arrays.
    from textwrap import dedent
    source=getsource(func)
    assert stop in source
    body=dedent(source.split('\n',1)[1].split(stop)[0])
    (A/'logs'/(func.__name__+'_fixture.py.txt')).write_text(body)
    env=dict(func.__globals__,**d)
    exec(compile(body,func.__code__.co_filename,'exec'),env)
    return env
with MonkeyPatch.context() as mp:
    v=capture(dot.test_compiled_dot_branches_and_graph,'    np.testing.assert_allclose(docs[parcel]',dict(tmp_path=tmp(),monkeypatch=mp))
    got=np.asarray(v['docs']['parcels']['result']['haemoglobin'])
    ref=v['expected']
    assert np.max(abs(got-ref))<1e-12
    csvout(S/'DOT.csv',[dict(parcel=i+1,sample=t,analytic=ref[i,t],reconstructed=got[i,t],residual=got[i,t]-ref[i,t]) for i,t in np.ndindex(got.shape)])
    dump(S/'DOT_DAG.json',v['dag'].model_dump(mode='json'))
    dump(S/'DOT_outputs.json',v['docs'])
    csvout(B/'S7_DOT.csv',[dict(atom=a.atom_id,status=a.status) for a in v['result'].atom_results])
with MonkeyPatch.context() as mp:
    v=capture(gh.test_processed_hb_discover_dry_run_run_golden_path,'    dry = dry_run_processed_hb',dict(tmp_path=tmp(),monkeypatch=mp))
    d=v['compiled']; preset=v['preset']; preset['solver']['confirmatory']=True
    flow=read(R/'configs/vendor_processed_hb_flow.json')
    flow['solver']['confirmatory']=True
    print(validate_flow_dict(flow),flush=True)
    rows=[]
    for flag in [False,True]:
        preset['scientific_parameters_frozen']=flag
        dump(d/'processed_hb_preset.json',preset)
        dump(S/f'processed_preset_{flag}.json',preset)
        try:
            res=gh.run_processed_hb(d,v['project'])
        except Exception as e:
            print(str(e),flush=True)
            assert not flag and 'scientific_parameters_frozen' in str(e)
            rows.append(dict(frozen=flag,status='blocked',message=str(e)))
        else:
            print(str(res)[:300],flush=True)
            assert flag and res['successful_record_pairs']==1
            dest=S/'processed_hb'
            shutil.copytree(Path(res['derivatives']),dest,dirs_exist_ok=True)
            rows.append(dict(frozen=flag,status='completed',message='one record pair',csv_files=len(list(dest.glob('*.csv')))))
    csvout(B/'S7_processed_gate.csv',rows)
rng=np.random.default_rng(20261213)
n=40; p=48; k=3
site=np.repeat(np.arange(k),n)
grp=np.tile([0,1],n*k//2)
ids=[f'S{i+1:03}' for i in range(k*n)]
beta=np.linspace(-.8,.8,p)
shift=rng.normal(scale=1.7,size=(k,p))
data=shift[site]+np.array([.7,1.,1.4])[site,None]*rng.normal(size=(n*k,p))+grp[:,None]*beta
metadata=[dict(participant_id=pid,site=str(int(s)+1),group=str(g)) for pid,s,g in zip(ids,site,grp)]
out=harmonize_cohort(data,metadata,subject_ids=ids,fit_scope='descriptive_cohort',categorical_covariates=('group',))
corrected=out['harmonized_data']
records=[];scores=[];summary=[]
_,_,vt=np.linalg.svd(data-data.mean(0),full_matrices=False)
for mode,x in [('raw',data),('harmonized',corrected)]:
    proj=(x-x.mean(0))@vt[:2].T
    for idx,m in enumerate(metadata):scores.append(dict(**m,stage=mode,PC1=proj[idx,0],PC2=proj[idx,1]))
    y=x.reshape(k,n,p)
    ssb=n*((y.mean(1)-x.mean(0))**2).sum(0)
    ssw=((y-y.mean(1,keepdims=True))**2).sum((0,1))
    mb=ssb/(k-1);mw=ssw/(k*(n-1))
    b=x[grp==1].mean(0)-x[grp==0].mean(0)
    table=pd.DataFrame(dict(stage=mode,feature=np.arange(p),eta2=ssb/(ssb+ssw),F=mb/mw,icc=(mb-mw)/(mb+(n-1)*mw),beta_true=beta,beta_hat=b))
    records.append(table)
    summary.append(dict(stage=mode,median_eta2=table.eta2.median(),median_F=table.F.median(),median_ICC=table.icc.median(),beta_RMSE=np.mean((b-beta)**2)**.5,beta_correlation=np.corrcoef(b,beta)[0,1]))
csvout(B/'S7_ComBat.csv',summary)
csvout(S/'ComBat_features.csv',pd.concat(records))
csvout(S/'ComBat_PCA.csv',scores)
np.savez(S/'ComBat.npz',raw=data,harmonized=corrected,site=site,group=grp,beta=beta,loadings=vt[:2])
print(summary)
