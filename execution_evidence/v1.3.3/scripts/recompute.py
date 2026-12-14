"""Run individual scientific analyses in a new directory. See REPRODUCE.md."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import time
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "source_data"
TAPPING = ("branches", "cache", "topology", "workers", "hybrid", "recovery")
JOBS = (*TAPPING, "whitening", "interop", "demo", "batch_descriptives", "wholehead")


def verify_inputs(root, inventory, fields):
    with (DATA / inventory).open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            for pattern, key in fields:
                relative = pattern.format(**row)
                if not relative:
                    continue
                digest = hashlib.sha256()
                with (root / relative).open("rb") as f:
                    for block in iter(lambda: f.read(1024 * 1024), b""):
                        digest.update(block)
                if digest.hexdigest() != row[key]:
                    raise ValueError(f"Unexpected SHA-256 for {relative}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("jobs", choices=JOBS, nargs="+")
    parser.add_argument("--software", type=Path, required=True, help="fnirs-flow v1.3.3 checkout")
    parser.add_argument("--tapping", type=Path)
    parser.add_argument("--ds007738", type=Path)
    parser.add_argument("--nirsspm", type=Path)
    parser.add_argument("--cedalion", type=Path, help="Python executable for the Cedalion worker")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Analysis scripts require Python without -O.")
    for jobs, opt in [(TAPPING, "tapping"), (("wholehead",), "ds007738"),
                      (("interop",), "nirsspm"), (("workers", "hybrid"), "cedalion")]:
        if set(jobs).intersection(args.jobs) and not getattr(args, opt):
            parser.error(f"Missing --{opt}")
    software = args.software.resolve()
    commit = json.loads((ROOT / "versions.json").read_text())["commit"]
    if subprocess.check_output(["git", "-C", software, "rev-parse", "HEAD"], text=True).strip() != commit:
        parser.error("Software checkout differs from the study commit.")
    out = args.output.resolve()
    if ROOT in out.parents:
        parser.error("Use an output directory outside the evidence snapshot.")
    if set(TAPPING).intersection(args.jobs):
        verify_inputs(args.tapping, "tapping_inputs.csv", [
            ("{subject}/nirs/{filename}", "sha256"),
            ("{subject}/nirs/{subject}_task-tapping_events.tsv", "event_sha256")])
    if "wholehead" in args.jobs:
        verify_inputs(args.ds007738, "ds007738_inventory.csv",
                      [("{snirf_path}", "local_sha256"), ("{event_path}", "event_sha256")])
    out.mkdir(parents=True, exist_ok=False)
    work = out / ".work"
    for name in ("logs", "tables", ".work", "source_data"):
        (out / name).mkdir()
    paths = [software, software / "tests", software / "tests/integration", ROOT / "scripts"]
    if os.environ.get("PYTHONPATH"):
        paths.append(os.environ["PYTHONPATH"])
    env = dict(os.environ, A=str(out), R=str(software), PYTHONPATH=os.pathsep.join(map(str, paths)),
               VECLIB_MAXIMUM_THREADS="1", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1",
               NUMEXPR_NUM_THREADS="1", MKL_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
    for key, path in [("C", args.cedalion), ("T", args.tapping), ("N", args.nirsspm), ("DS", args.ds007738)]:
        env[key] = str(path.absolute() if path else work / "unused")
    env["FNIRS_RESEARCH_TAPPING_DIR"] = env["T"]

    def run(job, driver=None, **extra):
        script = driver or ROOT / "scripts/analysis" / (job + ".py")
        print("Running", job, flush=True)
        with (out / "logs" / (job + ".log")).open("w") as log:
            subprocess.run([sys.executable, script], cwd=out, env={**env, **extra}, check=True,
                           stdout=log, stderr=subprocess.STDOUT)

    def seed(name):
        dest = out / "source_data" / name
        dest.parent.mkdir(exist_ok=True, parents=True)
        if not dest.exists():
            shutil.copyfile(DATA / name, dest)

    for job in args.jobs:
        if job == "branches":
            seed("flow.json")
            seed("tapping_v1.3.3.fnirsflow.zip")
        elif job == "cache":
            seed("plan.json")
            for branch in ("main", "joint"):
                for path in (DATA / "branches" / branch).iterdir():
                    if path.name.endswith(("_channel_results.csv", "execution_dag.json")):
                        seed(path.relative_to(DATA))
        elif job == "hybrid":
            seed("independent/recording_contrasts.csv")
        elif job == "batch_descriptives":
            for name in ("paired_runs.csv", "initial/channels.zip", "adjusted/channels.zip"):
                seed("ds007738/" + name)
        elif job == "recovery":
            seed("relink_checks.csv")
            # Use a private loopback server with an OS-assigned port and a clean store.
            import re
            log = out / "logs" / "server.log"
            data = work / "tapping"
            shutil.copytree(args.tapping, data)
            local = dict(env, FNIRS_PROJECT_STORE_DIR=str(work / "projects"),
                         FNIRS_ALLOWED_PATH_ROOTS=str(data), T=str(data), NO_PROXY="127.0.0.1",
                         no_proxy="127.0.0.1")
            with log.open("w") as stream:
                proc = subprocess.Popen([sys.executable, "-m", "uvicorn", "fnirs_flow.api.app:app",
                                         "--host", "127.0.0.1", "--port", "0", "--no-use-colors"],
                                        cwd=out, env=local, stdout=stream, stderr=subprocess.STDOUT)
                try:
                    for _ in range(180):
                        if proc.poll() is not None:
                            raise RuntimeError(f"Local server stopped. See {log}")
                        url = re.search(r"Uvicorn running on (http://127[.]0[.]0[.]1:[0-9]+)", log.read_text())
                        if url:
                            break
                        time.sleep(0.5)
                    else:
                        raise TimeoutError(f"Local server failed to start. See {log}")
                    for stage in ("recovery", "scope"):
                        run(stage, LOCAL_TRIAL_URL=url.group(1) + "/api/projects", **local)
                finally:
                    proc.terminate()
                    proc.wait(timeout=60)
            continue
        elif job == "wholehead":
            seed("ds007738_inventory.csv")
            for arm in ("initial", "adjusted"):
                folder = work / arm
                folder.mkdir()
                (folder / "commit.txt").write_text(commit + "\n")
                with ZipFile(DATA / "ds007738" / arm / "reports.zip") as z:
                    for name in ("run_wholehead.py", "wholehead_batch.py"):
                        (folder / name).write_bytes(z.read("workflow/" + name))
                run(arm, folder / "run_wholehead.py", FNIRS_DATASET_ROOT=env["DS"],
                    FNIRS_ANALYSIS_OUTPUT=str(folder))
            for stage in ("ds_summary", "bands", "batch_descriptives"):
                run(stage)
            continue
        run(job)


if __name__ == "__main__":
    main()
