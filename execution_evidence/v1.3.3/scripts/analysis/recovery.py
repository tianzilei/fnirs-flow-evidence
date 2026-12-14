from base import *
import requests,time,uuid
base=os.environ['LOCAL_TRIAL_URL']
ref={r.table:r.browser for r in pd.read_csv(S/'relink_checks.csv').itertuples()}
def api(url,body=None,expected=(200,202),discard=False):
    r=requests.request('GET' if body is None else 'POST',url,json=body,timeout=90,stream=discard)
    assert r.status_code in expected,(url,r.status_code,r.text[:600])
    if discard:
        r.close()
        log.append(dict(method='GET' if body is None else 'POST',route=url.split('/guided-task')[-1],status=r.status_code))
        return
    return r.json()
def trial(index,mode):
    project=api(base,dict(name='Validation '+mode+' '+str(index),data_root=str(T)))
    root=base+'/'+project['id']; g=root+'/guided-task'
    state=api(g,dict(mode='own',revision=project['revision']))
    bound=api(g+'/bind',dict(revision=state['revision']))
    sel=dict(record_id='sub-01_task-tapping',positive='Tapping/Left',negative='Control',short_channel='apply',revision=bound['revision'])
    plan=api(g+'/prepare',sel)
    args={k:plan[k] for k in ['plan_id','preview_record_id','formal_record_ids']}
    args['approved_by']='Automated validation v1.3.3'
    info=dict(mode=mode,trial=index,project=project['id'],plan_id=plan['plan_id'])
    if mode=='no_lookup':
        api(g+'/confirmation',args,discard=True)
        return dict(**info,dropped=len(log),completed=False,reason='Client has no approval ID and no lookup or repeat signature allowed')
    if mode=='lookup':
        api(g+'/confirmation',args,discard=True)
        ack=api(g+'/confirmation?view=receipt')
        assert ack['status']=='current'
        cid=ack['next_request']['body']['confirmation_id']
    else:
        ack=api(g+'/confirmation',args)
        cid=ack.get('confirmation',ack)['confirmation_id']
    def submit(path,body,check):
        data=dict(body,confirmation_id=cid,idempotency_key=uuid.uuid4().hex)
        if mode=='interrupted':api(g+path,data,discard=True)
        job=api(g+path,data)
        aid=job['attempt_id']
        if mode=='interrupted':
            for i in range(7):api(g+check+aid,discard=True)
        for i in range(240):
            detail=api(g+check+aid)
            if detail['status']=='completed':return aid
            assert detail['status'] not in ['failed','cancelled'],str(detail)[:800]
            time.sleep(.5)
        raise TimeoutError(aid)
    pv=submit('/previews',dict(record_id=sel['record_id']),'/previews/')
    rid=submit('/runs',dict(preview_id=pv),'/attempts/')
    if mode=='interrupted':api(g+'/export-package/preview',dict(run_id=rid),discard=True)
    review=api(g+'/export-package/preview',dict(run_id=rid))
    export=api(g+'/export-package/confirm',dict(run_id=rid,review_id=review['review_id'],archived_by='Automated validation v1.3.3'))
    with zipfile.ZipFile(export['package_path']) as z:
        count=sum(hashlib.sha256(z.read(k)).hexdigest()==v for k,v in ref.items())
    assert export['verified'] and count==6 and export['run_id']==rid
    def jobs():return [[j['attempt_id'] for j in api(x)] for x in [g+'/previews',root+'/attempts']]
    assert jobs()==[[pv],[rid]]
    if index==1 and mode=='interrupted':
        attempts=[]
        for key,changes in [('reduce_formal',dict(formal_record_ids=args['formal_record_ids'][:-1])),('switch_preview',dict(preview_record_id=args['formal_record_ids'][1])),('change_short',dict(short_channel='omit'))]:
            res=api(g+'/confirmation',{**args,**changes},expected=(409,422))
            attempts.append(dict(case=key,response=res))
        assert jobs()==[[pv],[rid]]
        dump(S/'scope_checks.json',dict(rejected=attempts,unchanged=jobs()))
    return dict(**info,completed=True,dropped=len(log),preview=pv,formal=rid,tables=count,archive_sha=sha(Path(export['package_path'])))
rows=[]
for mode in ['interrupted','lookup','no_lookup']:
    for i in range(1,5):
        log=[]
        row=trial(i,mode); print(row,flush=True)
        rows.append(row);csvout(B/'S5_recovery.csv',rows)
        dump(S/'recovery'/f'{mode}_{i}.json',dict(result=row,dropped=log))
