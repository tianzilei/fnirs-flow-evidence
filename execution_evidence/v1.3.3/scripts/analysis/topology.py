"""Reproduce the five-recording optional test and independently build each signed filtration."""
from base import *
import mne, gudhi, itertools
from fnirs_flow.execution.operations import OperationContext, create_default_registry
reg=create_default_registry()
class Backend:backend_id='mne_nirs'
def op(name,data,**kw):return reg.execute(name,OperationContext(Backend(),data,kw))
assert len(paths)==5
frames=[]; bars=[]; inputs=[]
for p in paths:
    subject=p.parents[1].name
    raw=mne.io.read_raw_snirf(p,preload=True,verbose='ERROR')
    od=mne.preprocessing.nirs.optical_density(raw,verbose='ERROR')
    with np.errstate(all='ignore'):hb=mne.preprocessing.nirs.beer_lambert_law(od,ppf=6.)
    hb.filter(.01,.2,verbose='ERROR')
    ef=op('edge_centric_connectivity',hb,chromophore='hbo')
    ho=op('higher_order_connectivity',hb,chromophore='hbo')
    w=op('triplet_cofluctuation',hb,chromophore='hbo',frame_indices=np.linspace(0,hb.n_times-1,8,dtype=int))
    c=op('simplicial_complex',w)
    ph=op('persistent_homology',c)
    sc=op('homological_scaffold',ph)
    assert sc['frame_count']==8 and np.isfinite(ef['connectivity_matrix']).all() and np.isfinite(ho['hofc']).all()
    pairs=list(itertools.combinations(range(len(w['nodes'])),2))
    ix={pair:i for i,pair in enumerate(pairs)}
    tri=list(itertools.combinations(range(len(w['nodes'])),3))
    assert np.array_equal(tri,w['triples'])
    for k,f in enumerate(w['frame_indices']):
        e=w['edges'][k]; v=w['weights'][k]
        tree=gudhi.SimplexTree()
        for pair,val in zip(pairs,e):tree.insert(pair,filtration=-val)
        included=[]
        for triple,val in zip(tri,v):
            included.append(val<=min(e[ix[pair]] for pair in itertools.combinations(triple,2)))
            if included[-1]:tree.insert(triple,filtration=-val)
        assert np.array_equal(included,c['included'][k])
        tree.persistence(homology_coeff_field=2,persistence_dim_max=True)
        ref=sorted(map(tuple,tree.persistence_intervals_in_dimension(1)))
        got=sorted((-b['birth'], np.inf if b['death'] is None else -b['death']) for b in ph['h1'][k])
        assert got==ref
        frames.append(dict(subject=subject,frame=f,seconds=f/hb.info['sfreq'],samples=hb.n_times,nodes=len(w['nodes']),edges=len(e),triplets=len(v),included=sum(included),n_H1=len(ref),essential=sum(np.isinf(y) for x,y in ref),exact=got==ref))
        for i,((b,d),(x,y)) in enumerate(zip(got,ref)):
            bars.append([subject,f,i,b,d,x,y,np.isinf(d)])
    inputs.append(dict(subject=subject,filename=p.name,sha256=sha(p),event_sha256=sha(p.with_name(p.name.replace('nirs.snirf','events.tsv')))))
    np.savez_compressed(S/(subject+'_networks.npz'),nodes=w['nodes'],edge_index=ef['edge_index'],efc=ef['connectivity_matrix'],hofc=ho['hofc'],triples=w['triples'],frame_indices=w['frame_indices'],edges=w['edges'],weights=w['weights'],included=c['included'],scaffold=sc['scaffold'])
    print(subject,len(bars),flush=True)
csvout(S/'topology_frames.csv',frames)
csvout(S/'tapping_inputs.csv',inputs)
csvout(S/'H1_intervals.csv',pd.DataFrame(bars,columns='subject frame interval flow_birth flow_death gudhi_birth gudhi_death essential'.split()))
