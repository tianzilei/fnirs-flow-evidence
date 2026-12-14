from base import *
from fnirs_flow.execution.service import ExecutionService
from fnirs_flow.execution.engine import RunContext
from fnirs_flow.settings import Settings
from test_backend_worker_routing import _mixed_dag
import sys
settings=Settings(backend_python_cedalion=Path(os.environ['C']),backend_python_mne_nirs=Path(sys.executable),preprocessing_cache=False)
p=paths[0]
v=ExecutionService(runtime_settings=settings)._execute_run(RunContext(run_id=p.stem,subject='01',task='tapping',data_path=str(p)),{},_mixed_dag(),tmp())
print([(r.atom_id,r.status,r.error) for r in v.atom_results])
dump(S/'worker_router.json',[dict(id=a.atom_id,status=a.status,worker=a.provenance.get('backend_worker'),versions=a.provenance.get('backend_versions'),output=a.output_handles) for a in v.atom_results])
assert v.status=='completed' and {a.provenance.get('backend_worker') for a in v.atom_results}=={'cedalion','mne_nirs'}
