"""Check archived CSV integrity. Describe rows separately for each chromophore and task."""
from base import *
import io
q=pd.read_csv(S/'ds007738/paired_runs.csv')
rows=[]
for arm in ('initial','adjusted'):
    with zipfile.ZipFile(S/'ds007738'/arm/'channels.zip') as z:
        for _,v in q[q[arm]=='completed'].iterrows():
            raw=z.read(v.run_id+'_channels.csv')
            assert hashlib.sha256(raw).hexdigest()==v[arm+'_digest']
            table=pd.read_csv(io.BytesIO(raw),float_precision='round_trip')
            assert table.channel_idx.is_unique and table.chromophore.value_counts().to_dict()=={'hbo':567,'hbr':567}
            name,=[k for k in table if k.endswith('_beta')]
            assert np.isfinite(table[name]).all()
            for chrom,g in table.groupby('chromophore'):
                rows.append(dict(arm=arm,task=v.task,run_id=v.run_id,participant=v.participant,signal=v.input_sha256,contrast=name,chromophore=chrom,n=len(g),run_mean_M=g[name].mean(),run_median_M=g[name].median()))
d=pd.DataFrame(rows)
assert len(d)==2*(55+183)
csvout(S/'ds007738/chromophore_runs.csv',d)
by=['arm','task','contrast','chromophore']
p=d.groupby(by+['participant'],as_index=False).agg(runs=('run_id','size'),participant_mean_M=('run_mean_M','mean'))
csvout(S/'ds007738/chromophore_participants.csv',p)
q=p.groupby(by,as_index=False).agg(n_runs=('runs','sum'),n_participants=('participant','size'),mean_M=('participant_mean_M','mean'),sd_M=('participant_mean_M','std'),median_M=('participant_mean_M','median'))
csvout(B/'S8_chromophores.csv',q)
print(q.to_string(index=False))
