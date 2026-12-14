from base import *
from copy import deepcopy
from fnirs_flow.history.zip_json_store import ZipJsonHistoryStore
from fnirs_flow.history.service import HistoryService
from fnirs_flow.history.canonical import compute_semantic_flow_id
from fnirs_flow.flow.empty_markers import create_empty_marker_atom,EMPTY_MARKER_SPECS
from fnirs_flow.compiler.compiler import compile_flow
from fnirs_flow.execution.service import ExecutionService
from fnirs_flow.execution.models import ExecutionRequest
from fnirs_flow.validation.api import validate_flow
from fnirs_flow.exporters.package_importer import import_package
from fnirs_flow.settings import Settings
def build(name):
    f=read(S/'flow.json')
    a={x['id']:x for x in f['flow_atoms']}
    if name=='ar1':a['first_level_glm']['config']['noise_model']='ar1'
    if name=='joint':a['guided_short_channel']['config']['method']='joint_ols'
    if name=='skip':
        del a['guided_short_channel']
        reason='Sensitivity analysis without short-channel regression.'
        f['metadata']['checklist']['guided_task']['selection'].update(short_channel='omit',omission_reason=reason)
        marker=create_empty_marker_atom(EMPTY_MARKER_SPECS[1])
        marker['config']['skip_reason']=reason
        marker['metadata'].update(skip_reason=reason,auto_generated_empty_atom=False)
        a[marker['id']]=marker
        f['flow_atoms']=list(a.values())
        f['edges']=[e for e in f['edges'] if 'guided_short_channel' not in (e['source'],e['target'])]
        for edge in f['edges']:
            if edge['source']=='optical_density' and edge['target']=='motion_correction':
                edge.update(target='empty_preprocessing',target_handle='marker_in')
        for i,(s,t,sh,th) in enumerate([('empty_preprocessing','motion_correction','marker_out','od_data'),('beer_lambert_law','first_level_glm','hb_data','haemoglobin')]):
            f['edges'].append(dict(id='e-skip-'+str(i),source=s,target=t,source_handle=sh,target_handle=th))
    from fnirs_flow.flow.models import FlowGraph
    return FlowGraph.model_validate(f).model_dump(mode="json",by_alias=True,exclude_none=True)
if __name__=='__main__':
    work=tmp()
    h=HistoryService(ZipJsonHistoryStore(work))
    root=h.initialize(build('main'))
    checks=[]
    names=['main','ar1','joint','skip']
    for name in names:
        f=build(name)
        if name=='main': cid=root
        else:
            h.create_branch('branch-'+name,root)
            h.checkout('branch-'+name)
            cid=h.commit(f,'Test '+name)
            dump(S/'vcs'/f'diff_{name}.json',h.diff(root,cid).model_dump(mode='json'))
        print(name,cid,flush=True)
        assert compute_semantic_flow_id(h.get_current_flow())==compute_semantic_flow_id(f)
        report=validate_flow(f)
        print('validation',str(report.errors)[:440],flush=True)
        assert not report.errors
        proj=work/name
        import_package(S/'tapping_v1.3.3.fnirsflow.zip',proj,relink_data=True,data_root=T,project_layout=True,persist_binding=False)
        comp=proj/'compiled'
        manifest=read(comp/'data_manifest.json')
        compile_flow(f,proj)
        dump(comp/'data_manifest.json',manifest)
        run=work/(name+'_results')
        result=ExecutionService(runtime_settings=Settings(preprocessing_cache=False)).execute(ExecutionRequest(project_dir=str(proj),outdir=str(run),data_root=str(T)))
        print(name,[x.status for x in result.run_results],flush=True)
        assert len(result.run_results)==5 and all(x.status=='completed' for x in result.run_results),str(result.run_results)[:600]
        dest=S/'branches'/name
        dest.mkdir(exist_ok=True,parents=True)
        dump(dest/'flow.json',f)
        shutil.copyfile(comp/'execution_dag.json',dest/'execution_dag.json')
        shutil.copyfile(run/'derivatives/reports/methods.txt',dest/'methods.txt')
        for p in (run/'derivatives/channel').glob('*_channel_results.*'):shutil.copyfile(p,dest/p.name)
        for p in (run/'derivatives/group').glob('channel_group_summary.csv'):shutil.copyfile(p,dest/p.name)
        for p in run.rglob('*glm_summary.json'):shutil.copyfile(p,dest/p.name)
        checks.append(dict(branch=name,commit=cid,parent='' if name=='main' else root,semantic_flow_hash=compute_semantic_flow_id(f),methods_sha256=sha(dest/'methods.txt'),skip_reason_in_methods='Sensitivity analysis without' in (dest/'methods.txt').read_text()))
        csvout(B/'S12_vcs.csv',checks)
    h.checkout('main')
    assert h.get_head_commit().commit_id==root
    shutil.copytree(work/'history',S/'vcs/history',dirs_exist_ok=True)
