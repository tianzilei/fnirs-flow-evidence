from base import *
from fnirs_flow.adapters import homer3_export as he,homer3_import as hi,analyzir_export as ae,analyzir_import as ai
from fnirs_flow.registry.atom_templates import create_method_atom_library
from fnirs_flow.registry.scenarios import ScenarioRegistry
from fnirs_flow.registry.methodatom_library import PACKAGE_LIBRARY_DIR
from fnirs_flow.acquisition.anatomy import ATLASES,label_channels
from fnirs_flow.acquisition.reference_data import resolve_nirsspm_reference_dir
from fnirs_flow.adapters.nirsspm_projection import run_nirsspm_surface_projection_csv
from scipy.io import loadmat
rows=[]
for a in create_method_atom_library().all():
    d=a.model_dump(mode='json',by_alias=True)
    rows.append({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for k,v in d.items()})
csvout(B/'S11_templates.csv',rows)
csvout(B/'T2_templates.csv',pd.DataFrame(rows).groupby('category').size().reset_index(name='templates'))
dump(B/'S11_scenarios.json',[a.model_dump(mode='json') for a in ScenarioRegistry().all()])
csvout(B/'S2_evidence.csv',[dict(resource=p.stem,n=len(pd.read_csv(p)),sha256=sha(p)) for p in sorted(PACKAGE_LIBRARY_DIR.glob('*.csv'))])
rows=[]
for name,tab in [('Homer3 import',hi.HOMER3_TO_ATOM),('Homer3 export',he.ATOM_TO_HOMER3),('AnalyzIR import',ai.ANALYZIR_TO_ATOM),('AnalyzIR export',ae.ATOM_TO_ANALYZIR)]:
    for key,d in tab.items():rows.append([name,key,json.dumps(d,default=str)])
csvout(B/'S10_mapping.csv',pd.DataFrame(rows,columns=['route','input','mapping']))
root=S/'adapters';root.mkdir(exist_ok=True)
cfg=root/'test.cfg'
cfg.write_text('[data] = hmrR_Intensity2OD(data)\n[data] = hmrR_MotionCorrectTD(data)\n[data] = hmrR_BandpassFilt(data, 0.2, 0.01, 2)\n[data] = hmrR_OD2Conc(data, [6, 6])\n')
src=hi.parse_homer3_cfg(cfg)
dump(root/'imported.json',src.model_dump(mode='json'))
h=he.convert_flow_to_homer3(src.atoms)
a=ae.convert_flow_to_analyzir(src.atoms)
he.write_homer3_mapping_report(h,root);ae.write_analyzir_mapping_report(a,root)
ret=[]
for key,obj in [('Homer3',hi.parse_homer3_json(he.write_homer3_config(h,root))),('AnalyzIR',ai.parse_analyzir_r_script(ae.write_analyzir_script(a,root)))]:
    dump(root/(key+'_return.json'),obj.model_dump(mode='json'))
    print(key,[i['config'] for i in obj.atoms],flush=True)
    for i,(typ,params) in enumerate([('optical_density',{}),('tddr_motion',dict(method='tddr')),('bandpass_filter',dict(l_freq=.01,h_freq=.2)),('beer_lambert_law',dict(ppf=6.))]):
        atom=obj.atoms[i]; actual=atom['config'].get('parameters',atom['config'])
        ret.append(dict(path=key,step=i+1,expected=typ,returned=atom['atom_type'],operator_match=typ==atom['atom_type'],expected_params=json.dumps(params),actual_params=json.dumps(actual),parameter_match=all(actual.get(k)==v for k,v in params.items())))
csvout(B/'S12_roundtrip.csv',ret)
# A small, declared synthetic set of template-space head positions in millimetres.
points=[[-65,-20,62],[65,-20,62],[-52,45,53],[52,45,53],[0,-30,92],[-38,-80,52],[38,-80,52],[0,80,20]]
csvout(root/'head.csv',pd.DataFrame([[f'CH{i+1}',*x] for i,x in enumerate(points)],columns=['label','head_x','head_y','head_z']))
def project():
    return run_nirsspm_surface_projection_csv(root/'head.csv',tmp(),reference_dir=N)['output']
p=project()
assert p['rows']==project()['rows']
dump(root/'projection.json',{k:v for k,v in p.items() if k not in ['artifacts','paths']})
csvout(S/'projection.csv',p['rows'])
ref=resolve_nirsspm_reference_dir(N)
table=loadmat(ref/'nfri_functions/mat/XYZABLT.mat')['XYZABLT']
labels=[]; checks=[]
def check(name,xyz):
    source=dict(stage='mni_cortex',unit='mm',template_id=name,channels=[dict(channel_id=i+1,cortex_mni_mm=list(x)) for i,x in enumerate(xyz)])
    out=label_channels(source,ref,atlases=list(ATLASES),radius_mm=10)
    dump(root/(name+'_labels.json'),out)
    for x,c in zip(xyz,out['channels'],strict=True):
        mask=np.linalg.norm(table[:,:3]-x,axis=1)<=10
        for atlas,(col,_) in ATLASES.items():
            u,n=np.unique(table[mask,col],return_counts=True)
            rows=c['atlases'][atlas]
            assert [(r['label_id'],r['point_count']) for r in rows]==list(zip(u,n))
            assert np.allclose([r['fraction'] for r in rows],n/n.sum(),rtol=0,atol=1e-15)
            checks.append(dict(dataset=name,channel=c['channel_id'],atlas=atlas,n_points=mask.sum(),exact_counts=True))
            for r in rows:labels.append(dict(dataset=name,channel=c['channel_id'],atlas=atlas,**r))
check('projected',np.array([[r['projected_mni_'+ax] for ax in 'xyz'] for r in p['rows']]))
for name in ['channel_nfri_mni_estimation_sample','channel_NIRS_fMRI']:
    check(name,loadmat(ref/'Sample_data/Registration'/(name+'.mat'),simplify_cells=True)['preproc_info']['ch_MNI_mm'][:3].T)
csvout(S/'NFRI.csv',labels);csvout(B/'S12_atlas.csv',checks)
print(len(checks))
