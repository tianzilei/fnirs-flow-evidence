from base import *
import requests
url=os.environ['LOCAL_TRIAL_URL']
def post(url,body):
    r=requests.post(url,json=body,timeout=45);assert r.status_code==200,(r.status_code,r.text[:400]);return r.json()
project=post(url,dict(name='Plan scope validation',data_root=str(T)))
r=url+'/'+project['id']
g=r+'/guided-task'
state=post(g,dict(mode='own',revision=project['revision']))
bound=post(g+'/bind',dict(revision=state['revision']))
sel=dict(record_id='sub-01_task-tapping',positive='Tapping/Left',negative='Control',short_channel='apply',revision=bound['revision'])
plan=post(g+'/prepare',sel)
args={k:plan[k] for k in ['plan_id','preview_record_id','formal_record_ids']}
args['approved_by']='Automated validation v1.3.3'
ack=post(g+'/confirmation',args)
cid=ack.get('confirmation',ack)['confirmation_id']
new=post(g+'/prepare',dict(sel,short_channel='omit',omission_reason='Short-channel sensitivity check',revision=requests.get(g).json()['revision']))
assert new['plan_id']!=plan['plan_id']
res=requests.post(g+'/previews',json=dict(record_id=sel['record_id'],confirmation_id=cid,idempotency_key='reject-stale-preview'))
print(res.status_code,res.text[:240])
assert res.status_code in [409,422]
assert requests.get(g+'/previews').json()==requests.get(r+'/attempts').json()==[]
dump(S/'scope_policy.json',dict(original=plan['plan_id'],changed=new['plan_id'],response=res.json(),status=res.status_code,previews=0,formal=0))
