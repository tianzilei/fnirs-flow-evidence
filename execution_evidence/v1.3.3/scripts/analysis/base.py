import os, json, hashlib, zipfile, shutil, tempfile
from pathlib import Path
import numpy as np, pandas as pd
A=Path(os.environ['A'])
R=Path(os.environ['R'])
S=A/'source_data'
B=A/'tables'
W=A/'.work'
T=Path(os.environ['T'])
N=Path(os.environ['N'])
DS=Path(os.environ['DS'])
paths=sorted(T.glob('sub-0[1-5]/nirs/*_task-tapping_nirs.snirf'))
def dump(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False,default=lambda x:x.tolist() if hasattr(x,'tolist') else str(x))+'\n')
def read(p): return json.loads(p.read_text())
def csvout(p,r):
    p.parent.mkdir(parents=True,exist_ok=True)
    pd.DataFrame(r).to_csv(p,index=False)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def tmp():return Path(tempfile.mkdtemp(dir=W))
