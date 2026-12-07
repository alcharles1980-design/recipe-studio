"""Launch / watch / fetch a recipe-studio GPU job on Hugging Face Jobs. The token is read from the local login and
passed as a job secret; it is never printed.

  python launch.py launch TAG SCRIPT TIMEOUT_S FLAVOR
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
    setup = ('pip install -q -U huggingface_hub diffusers transformers accelerate peft sentencepiece protobuf pillow "jinja2>=3.1.6" '
             '&& python -c "import diffusers; print(diffusers.__version__)"')
    cmd = ['bash', '-c', f'{setup} && hf download "$REPO" {" ".join(names)} --repo-type dataset --local-dir /work '
                         f'&& cd /work && TAG={tag} python /work/recipe/{tag}.py']
    job = api.run_job(image=IMAGE, command=cmd, flavor=flavor, env={'REPO': REPO, 'TAG': tag},
                      secrets={'HF_TOKEN': get_token()}, timeout=int(timeout))
    print('job', job.id)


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
    cmd, *args = sys.argv[1:]
    {'launch': launch, 'status': status, 'logs': logs, 'fetch': fetch}[cmd](*args)
