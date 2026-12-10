"""Launch / watch / fetch a recipe-studio GPU job on Hugging Face Jobs. The token is read from the local login and
passed as a job secret; it is never printed.

  python launch.py launch TAG SCRIPT TIMEOUT_S FLAVOR [SPEC.json] [IMAGE.png ...]
        SPEC.json -> recipe/<TAG>.json; each IMAGE -> recipe/<TAG>_<file name> (e.g. the base to edit from)
        e.g. python launch.py launch pannacotta_v7 studio_job.py 720 a100-large pannacotta_v7.json ../results/00_clean_r.png
        Worst cost = price x timeout (a100-large $2.50 an hour: 720 s = $0.50). Up to $1 needs no approval.
  python launch.py status JOB
  python launch.py logs JOB
  python launch.py fetch TAG DEST
"""
import sys
import tarfile
from pathlib import Path

from huggingface_hub import HfApi, get_token, hf_hub_download

REPO = 'Greattests/qrl-exp0070-job'
IMAGE = 'pytorch/pytorch:2.6.0-cuda12.4-cudnn9-runtime'
api = HfApi()


def launch(tag, script, timeout, flavor, *extras):
    """extras: a spec JSON (uploaded as recipe/<tag>.json) and/or images (uploaded as recipe/<tag>_<name>)."""
    api.upload_file(path_or_fileobj=script, path_in_repo=f'recipe/{tag}.py', repo_id=REPO, repo_type='dataset',
                    commit_message=f'recipe job script {tag}')
    names = [f'recipe/{tag}.py']
    for x in extras:
        dest = f'recipe/{tag}.json' if x.endswith('.json') else f'recipe/{tag}_{Path(x).name}'
        api.upload_file(path_or_fileobj=x, path_in_repo=dest, repo_id=REPO, repo_type='dataset',
                        commit_message=f'recipe job input {tag}')
        names.append(dest)
    # diffusers pinned to the version every published photo was made with (0.43.0, logged 7 Dec 2026); the other
    # versions are printed into the job log - copy them into jobs/GPU_VERSIONS.md when they change.
    # 10 Dec 2026: httpx2 2.13 (pulled in by huggingface_hub) calls brotli's Decompressor.process(output_buffer_limit=...),
    # which the image's old brotli lacks -> TypeError mid-download. Upgrade brotli in every job (couscous_retake2/2b).
    setup = ('pip install -q -U "brotli>=1.2" huggingface_hub "diffusers==0.43.0" transformers accelerate peft sentencepiece protobuf pillow '
             '"jinja2>=3.1.6" && python -c "import diffusers, transformers, accelerate, peft, torch; print(\'versions\', '
             'diffusers.__version__, transformers.__version__, accelerate.__version__, peft.__version__, torch.__version__)"')
    cmd = ['bash', '-c', f'{setup} && hf download "$REPO" {" ".join(names)} --repo-type dataset --local-dir /work '
                         f'&& cd /work && TAG={tag} python /work/recipe/{tag}.py']
    job = api.run_job(image=IMAGE, command=cmd, flavor=flavor, env={'REPO': REPO, 'TAG': tag},
                      secrets={'HF_TOKEN': get_token()}, timeout=int(timeout))
    print('job', job.id)
    # job log for any later session (tools/session.py lists jobs launched but not yet fetched)
    from datetime import datetime, timezone
    log = Path(__file__).with_name('JOBS.tsv')
    new = not log.exists()
    with log.open('a') as f:
        if new:
            f.write('launched_utc\ttag\tjob\tflavor\ttimeout_s\n')
        f.write(f"{datetime.now(timezone.utc):%Y-%m-%dT%H:%M}\t{tag}\t{job.id}\t{flavor}\t{timeout}\n")


def status(job):
    j = api.inspect_job(job_id=job)
    print(j.status)


def logs(job):
    for line in api.fetch_job_logs(job_id=job):
        print(line)


def fetch(tag, dest):
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    files = [f for f in api.list_repo_files(REPO, repo_type='dataset') if f.startswith(f'recipe/outputs_{tag}_')]
    for f in sorted(files):
        p = hf_hub_download(REPO, f, repo_type='dataset', local_dir=dest / '_dl')
        with tarfile.open(p) as t:
            t.extractall(dest, filter='data')
        print('fetched', f)


if __name__ == '__main__':
    cmds = {'launch': launch, 'status': status, 'logs': logs, 'fetch': fetch}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        print(__doc__)
        sys.exit(2)
    cmds[sys.argv[1]](*sys.argv[2:])
