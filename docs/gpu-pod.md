# GPU pod

Each team can request one _pod_, a dedicated container environment with a GPU, for the days of the hackathon. Exact specification may depend on availability at the moment but the default option we aim to provide is a pod with one NVIDIA RTX PRO 6000 with 96 GB of GPU memory, 31 CPUs and 188 GB of memory. Each team member who shares his or her public SSH key will be able to log in to the pod over SSH as `root`, over SSH. The organisers will also have full access to the pods.

All member of one team who share their public key can log in at the same time. All will be logged in as `root`. They will all share the files, the processes, and the GPU. 

If a clear distinction between files, work, and processes of different members of a team is required, team members can:

- keep folders of their own in `/workspace` creating subfolders that clearly identifying them (e.g. `/workspace/anna`);
- name their tmux sessions;
- set their git identity per repository (section 4).

Below, `HOST` and `PORT` stand for the team's container address and port, which will be sent to by the organisers once the container is set up as a line like `ssh root@HOST -p PORT`.

## 1. SSH key

An SSH key is required if you want to log in. Therefore, make sure that you have one. 

1. Look for existing keys on the machine you are going to use: `ls ~/.ssh/*.pub` (macOS, Linux, Windows PowerShell).
2. If you do not have a key, create one. For example, run  
    ```
    ssh-keygen -t ed25519
    ```
   pressing Enter to keep the defaults (using a passphrase is recommended). 
3. Send the organisers your team's name and the contents of `~/.ssh/id_ed25519.pub`. **Make sure that you are sending the contents of the file ending with `.pub`! Never share the file without `.pub`.**

## 2. Connecting

**From a terminal:** `ssh root@HOST -p PORT`. The first time, answer `yes` when asked whether to trust the host.

**A shortcut:** put this in `~/.ssh/config` on your laptop, with your pod's values:

```
Host workshop-gpu
    HostName HOST
    Port PORT
    User root
    ForwardAgent yes
```

Then `ssh workshop-gpu` is enough, and `workshop-gpu` works in `scp`, `rsync` and IDEs (e.g., VS Code or PyCharm) too. `ForwardAgent yes` lets the pod use your own key for GitHub (section 4). If you have several keys, add `IdentityFile ~/.ssh/id_ed25519`.

**VS Code or Cursor:** install the "Remote - SSH" extension, run "Remote-SSH: Connect to Host…" from the command palette and pick `workshop-gpu`. Open the folder `/workspace`, install the Python and Jupyter extensions when VS Code offers them "in SSH: workshop-gpu", and choose `/usr/local/bin/python3` (or your own environment) as the interpreter. Notebooks then run on the pod's GPU.

**PyCharm Professional:** Remote Development (JetBrains Gateway), SSH with the shared  HOST, PORT and `root`. PyCharm Community has no remote development.

## 3. Important locations

| Path                                          | What                                                                                                   | Lasts                                                    |
|-----------------------------------------------|--------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| `/workspace`                                  | your work: 200 GB                                                                                      | as long as the pod exists data is saved between restarts |
| `/workspace/data/<task_name>`                 | the task's data: `train`, `dev`, `test`; use `colophons`, `beginnings` or `decorations` in place of `<task_name>` | preserved between restarts                               |
| `/workspace/.cache/huggingface`               | models downloaded from Hugging Face                                                                    | preserved between restarts as long as the pod exists     |
| everything else (`/root`, `/tmp`, the system) | 50 GB, including what `pip` installs outside `/workspace`                                              | not saved between restarts                               |

`/workspace` may be network storage. For training that requires reading many images fast, copying the data to the local disk (e.g., `cp -r /workspace/data/colophons /root/`) can speed it up but the copy will not survive a possible pod restart.

## 4. Adding your code

**A public repository:**

```
cd /workspace
git clone https://github.com/OWNER/REPO.git
```

**A private repository, with your own key** (nothing stored on the pod): connect with `ForwardAgent yes` (section 2) or `ssh -A root@HOST -p PORT`, with your GitHub key loaded on your laptop (`ssh-add ~/.ssh/id_ed25519`; on macOS `ssh-add --apple-use-keychain ~/.ssh/id_ed25519`). Then, on the pod:

```
git clone git@github.com:OWNER/REPO.git
```

While you're connected this way, whoever is root on the pod (your team, the organisers) could use your key too; if that matters to you, use a token instead.

**A private repository, with a token:** on GitHub, Settings, Developer settings, Fine-grained tokens with access to a specific repository only, Contents read and write. Consider setting an expiry date. Clone over HTTPS and provide the token as the password. The organisers can read the pod's files, so store no token that provide access to sensitive information. Consider revoking the token after the workshop.

**Signing commits** (set it inside the repository when several members share the pod):

```
git config user.name "Your Name"
git config user.email "you@example.org"
```

## 5. Copying files

`scp` takes the port as `-P` (capital), `ssh` as `-p`.

| To do | Command (on your laptop) |
| --- | --- |
| a file to the pod | `scp -P PORT model.pt root@HOST:/workspace/` |
| a folder to the pod | `scp -P PORT -r results root@HOST:/workspace/` |
| a file from the pod | `scp -P PORT root@HOST:/workspace/results/scores.json .` |
| a folder, resumable, only what changed | `rsync -avP -e "ssh -p PORT" results/ root@HOST:/workspace/results/` |
| with the shortcut | `scp model.pt workshop-gpu:/workspace/` |

In VS Code, drag files into the explorer, or right-click one and choose Download.

## 6. Python

**Ready to use:** `python3` is Python 3.12 with PyTorch 2.12.1 (CUDA 12.9) and the workshop's toolkit.

```
python3 -c "import torch; print(torch.cuda.get_device_name(), torch.cuda.mem_get_info())"
```

**Your own environment, keeping that PyTorch,** in `/workspace` so that it survives a restart:

```
python3 -m venv --system-site-packages /workspace/venv
source /workspace/venv/bin/activate
pip install transformers peft
```

**Another Python version with pyenv:** building one takes a few minutes.

```
pyenv install --list | grep -E "^ *3\.11"
pyenv install 3.11
cd /workspace/project
pyenv local 3.11
python -m venv .venv
source .venv/bin/activate
pip install torch
```

**PyTorch on this GPU:** the RTX PRO 6000 needs PyTorch 2.7 or newer, built for CUDA 12.8 or newer. `pip install torch` gives such a build; an older version fails with "no kernel image is available".

**The toolkit in any environment** (Python 3.10 or newer):

```
pip install git+https://github.com/NWO-Vidi-MsPhys/dh--lorentz--toolkit
```

**The task's notebook:** `git clone https://github.com/NWO-Vidi-MsPhys/dh--lorentz--toolkit /workspace/toolkit`, open `/workspace/toolkit/notebooks/<task_name>.ipynb` (in VS Code connected to the pod, for instance), and set `FOLDER = "/workspace/data/<task_name>"` in the cell that sets it. Use `colophons`, `beginnings` or `decorations` in place of `<task_name>`.

**Hugging Face:** models download into `/workspace/.cache/huggingface`. For gated models, `pip install -U huggingface_hub`, then `hf auth login` with a read token.

**Workers and threads:** `os.cpu_count()` and `nproc` report the host's 256 CPUs, not your 31. Use `$POD_CPUS` (set on the pod) for data loaders, e.g. `num_workers=int(os.environ["POD_CPUS"]) - 1`.

## 7. Long jobs and Jupyter

**tmux** keeps a job running when you disconnect:

| To do | Keys or command |
| --- | --- |
| start a session | `tmux new -s train` |
| leave it running | `Ctrl-b`, then `d` |
| come back | `tmux attach -t train` |
| list sessions | `tmux ls` |
| scroll | `Ctrl-b`, then `[`; arrows or PgUp; `q` to stop |

Keep a log: `python train.py 2>&1 | tee /workspace/train.log`.

**Notebooks:** the simplest is VS Code over Remote-SSH (section 2). For JupyterLab in your browser, start it on the pod (inside tmux):

```
jupyter lab --no-browser --allow-root --port 8888 --notebook-dir /workspace
```

then, on your laptop, `ssh -N -L 8888:localhost:8888 root@HOST -p PORT`, and open the `http://localhost:8888/lab?token=…` link Jupyter printed. Never open a port to the internet.

## 8. Checking the machine

| What | Command |
| --- | --- |
| system | `hostname`, `cat /etc/os-release`, `uname -r` |
| your CPUs | `echo $POD_CPUS` (`nproc` shows the host's) |
| CPU model | `lscpu | grep "Model name"` |
| your memory, used and limit | `cat /sys/fs/cgroup/memory.current /sys/fs/cgroup/memory.max` (`free` shows the host's) |
| processes | `htop` |
| GPU | `nvidia-smi`; live: `nvtop` or `watch -n 2 nvidia-smi` |
| GPU, compact, every 5 s | `nvidia-smi --query-gpu=memory.used,memory.total,utilization.gpu --format=csv -l 5` |
| your disk use | `du -sh /workspace` (your limit is 200 GB; `df` shows the whole shared storage) |
| the biggest folders | `du -sh /workspace/* | sort -h` |
| the system disk (50 GB) | `df -h /` |

## 9. Costs

Pod costs $2.72 an hour, about $70 for 24 hours but only the organizers can see the cost programmatically. 
Still, you can calculate the cost using the running time: 

```
ps -o etimes= -p 1 | awk '{ printf "running for %.1f h: about $%.0f at $2.72/h\n", $1 / 3600, $1 / 3600 * 2.72 }'
```

OpenRouter. To check how much you have spent, use the command below with the key in place of `$OPENROUTER_API_KEY`:

```
curl -s https://openrouter.ai/api/v1/key -H "Authorization: Bearer $OPENROUTER_API_KEY" | jq '.data | {usage, usage_daily, limit, limit_remaining, limit_reset}'
```

  `usage` is everything the key has spent, `usage_daily` today's (the UTC day), `limit_remaining` what's left before requests are refused with `402`; `null` means the key has no limit of its own, and only the account's balance applies.

- Each answer carries its own cost, in dollars, as `usage.cost` (with the `openai` Python client: `response.usage.cost`). Add it up over a run; run a few dozen images first to know what the whole set will cost.
- In the browser, for the account the key belongs to: [Activity](https://openrouter.ai/activity) (spending by model and day), [Credits](https://openrouter.ai/settings/credits) (the balance) and [Keys](https://openrouter.ai/settings/keys) (each key's spending and limit). If the key isn't from your own account, use the `curl` above.

## 10. Good practice and troubleshooting

- Push your code often and copy out results: the pod is deleted after the workshop.
- The GPU is your team's: agree among yourselves who runs what. `nvidia-smi` shows which processes hold memory.
- No web services open to the internet: use SSH tunnels (section 7).
- Ask the organisers before anything that would restart the pod.

| You see | What to do |
| --- | --- |
| `Permission denied (publickey)` | your key isn't the one you sent: `ssh -i ~/.ssh/id_ed25519 …`, or send the right `.pub` |
| `Connection refused`, or a timeout | the pod was restarted or replaced: ask the organisers for its current line |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` | `ssh-keygen -R "[HOST]:PORT"`, then connect again |
| `git@github.com: Permission denied` | connect with `ssh -A` (or `ForwardAgent yes`), after `ssh-add` on your laptop |
| `no kernel image is available` | PyTorch too old for this GPU: 2.7 or newer, CUDA 12.8 or newer |
| `CUDA out of memory` | `nvidia-smi` for other processes (a teammate's job, an idle notebook), `kill PID`; a smaller batch |
| `No space left on device` | the 50 GB system disk is full: move caches and environments to `/workspace`; `du -sh /root/.cache` |
| training slow, CPUs at 100% | too many workers or threads: at most `$POD_CPUS` |
