from base import *
import mne
mne.set_log_level('ERROR')
def inputs(arm):
    root=W/arm
    summary=read(root/'analysis_report.json')
    assert summary['validation']['passed'] and sum(summary['status_counts'].values())==223
    dest=S/'ds007738'/arm
    dest.mkdir(parents=True,exist_ok=True)
    dump(dest/'environment.json',read(root/'environment.json'))
    dump(dest/'analysis_report.json',summary)
    with zipfile.ZipFile(dest/'channels.zip','w',zipfile.ZIP_DEFLATED) as out:
        for p in sorted((root/'derivatives/channel_results').glob('*.csv')):
            assert len(pd.read_csv(p))==1134
            out.write(p,p.name)
        for p in sorted((root/'derivatives/reports').glob('*qc_channels.tsv')):out.write(p,'qc/'+p.name)
    return {r['run_id']:r for r in (read(p) for p in (root/'derivatives/run_results').glob('*.json'))}
a=inputs('initial');b=inputs('adjusted')
assert a.keys()==b.keys()
inv=pd.read_csv(S/'ds007738_inventory.csv',keep_default_na=False).set_index('snirf_path')
rows=[];pairs=[];sensitivity=[]
for rid in sorted(b):
    x,y=a[rid],b[rid]
    assert x['relative_path']==y['relative_path']
    row=dict(run_id=rid,task=x['task'],participant='sub-'+x['subject'],input_sha256=inv.loc[x['relative_path'],'local_sha256'],nan_at_start=y.get('nonfinite_values_at_first_sample'),crop=y.get('discarded_leading_samples'),event_shift=y.get('event_onset_shift_samples'),reason=y.get('message',''))
    if y.get('discarded_leading_samples'):assert y['event_onset_shift_samples']==-1
    for arm,r in [('initial',x),('adjusted',y)]:
        root=W/arm/'derivatives'
        row[arm]=r['status']
        row[arm+'_SCI_pass']=bool(r.get('qc',{}).get('qc_gate_passed',False))
        row[arm+'_SCI_fraction']=r.get('qc',{}).get('sci_pass_rate')
        if r['status']!='data_invalid':
            values=pd.read_csv(next((root/'reports').glob(rid+'_*qc_channels.tsv')),sep='\t',float_precision='round_trip').sci.to_numpy()
            assert len(values)==1134 and (values>=.8).mean()==r['qc']['sci_pass_rate']
            for cut in [.5,.6,.7,.8,.9]:sensitivity.append([rid,arm,cut,sum(values>=cut),sum(values>=cut)>=567])
        if r['status']=='completed':
            row[arm+'_digest']=sha(root/'channel_results'/(rid+'_channels.csv'))
    if x['status']=='completed':
        assert row['initial_digest']==row['adjusted_digest']
        row['file_identical']=True
    if y['status']=='qc_failed':
        raw=mne.io.read_raw_snirf(DS/y['relative_path'],preload=True,verbose='ERROR')
        v=raw.get_data()[:,y['discarded_leading_samples']:]
        dist=mne.preprocessing.nirs.source_detector_distances(raw.info)*1000
        grouped={}
        for i,ch in enumerate(raw.ch_names):
            pair,wave=ch.split()
            grouped.setdefault(pair,{})[wave]=i
        assert len(grouped)==567
        means=v.mean(1)
        for pair,ix in grouped.items():
            i,j=ix['760'],ix['850']
            assert abs(dist[i]-dist[j])<1e-8
            assert np.isfinite(values[[i,j]]).all()
            pairs.append(dict(run_id=rid,channel=pair,sci_760=values[i],sci_850=values[j],sci=min(values[i],values[j]),passed=min(values[i],values[j])>=.8,discordant=(values[i]>=.8)!=(values[j]>=.8),weak_intensity=min(means[i],means[j]),distance_mm=dist[i]))
    rows.append(row)
q=pd.DataFrame(rows)
out=S/'ds007738'
csvout(out/'paired_runs.csv',q);csvout(out/'residual_pairs.csv',pairs)
sens=pd.DataFrame(sensitivity,columns=['run','arm','cutoff','columns','pass_gate'])
csvout(out/'SCI_thresholds.csv',sens)
csvout(B/'S9_thresholds.csv',sens.groupby(['arm','cutoff']).pass_gate.sum().reset_index())
p=pd.DataFrame(pairs)
csvout(B/'S9_residual_QC.csv',p.groupby(['run_id','passed']).agg(pairs=('channel','size'),intensity=('weak_intensity','median'),distance_mm=('distance_mm','median')).reset_index())
def stats(g):
    ss={'entries':len(g),'signal_hashes':g.input_sha256.nunique(),'cropped':int(g.crop.sum()),'identical':int(g.file_identical.sum())}
    for tag in ['initial','adjusted']:
        ss.update({tag+'_'+a:int((g[tag]==a).sum()) for a in ['completed','preprocessed_no_glm','qc_failed','data_invalid']})
        ss[tag+'_pass']=int(g[tag+'_SCI_pass'].sum())
        ss[tag+'_subjects']=g[g[tag]=='completed'].participant.nunique()
        ss[tag+'_distinct_signals']=g[g[tag]=='completed'].input_sha256.nunique()
    return ss
s=[dict(task=t,**stats(g)) for t,g in q.groupby('task')]+[dict(task='All',**stats(q))]
csvout(B/'S8_S9_batch.csv',s)
print(s[-1]);print(pd.crosstab(q.initial,q.adjusted));print(p.groupby('passed').agg({'weak_intensity':'median','distance_mm':'median','sci':'size'}))
print(q[q.adjusted=='qc_failed'].participant.value_counts())
