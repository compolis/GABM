# Aire Quickstart — run GABM on Aire

This is the copy/paste path for running GABM on Leeds Aire with the canonical
concurrency entrypoint:
[scripts/hpc/aire/chat/run_chat_concurrency.sh](../../../scripts/hpc/aire/chat/run_chat_concurrency.sh).

For shared launcher-contract terminology, see
[HPC_Launcher_Contract.md](HPC_Launcher_Contract.md).

`scripts/hpc/aire/chat/run_chat_concurrency.sh` includes Slurm GPU defaults and
is the recommended direct submission path for reproducible Aire runs.
Use `CONDA_ENV_NAME` as the conda-environment selector.

---

## One-time setup

1. Prepare model cache and SIF under your Aire working directory (typically
   `/mnt/scratch/$USER/gabm`).
2. Clone GABM and create/activate your conda environment.
3. Confirm cluster modules needed by the launcher are available.

See [Running_On_HPC_Systems.md](Running_On_HPC_Systems.md) for broader Leeds
platform notes and setup background.

---

## Smoke-style concurrent run

If your site profile restricts exported variables, pass launcher controls via
`--export`, for example:

```bash
sbatch --export=ALL,CONDA_ENV_NAME=gabm-aire,SIF_IMAGE=/mnt/scratch/$USER/gabm/vllm-openai_v0.11.0.sif \
  scripts/hpc/aire/chat/run_chat_concurrency.sh --n-runs 4 --concurrency 2 --seed-mode increment --seed 42
```

```bash
CONDA_ENV_NAME=gabm-aire \
WORKING_DIR=/mnt/scratch/$USER/gabm \
HF_MODEL=Qwen/Qwen3-14B \
SIF_IMAGE=/mnt/scratch/$USER/gabm/vllm-openai_v0.11.0.sif \
sbatch scripts/hpc/aire/chat/run_chat_concurrency.sh \
  --n-runs 4 \
  --concurrency 2 \
  --seed-mode increment \
  --seed 42
```

Equivalent wrapper submission (backward-compatible):

```bash
CONDA_ENV_NAME=gabm-aire \
WORKING_DIR=/mnt/scratch/$USER/gabm \
HF_MODEL=Qwen/Qwen3-14B \
SIF_IMAGE=/mnt/scratch/$USER/gabm/vllm-openai_v0.11.0.sif \
sbatch scripts/hpc/aire/run_concurrency.sh \
  --n-runs 4 \
  --concurrency 2 \
  --seed-mode increment \
  --seed 42
```

---

## chat_opinion deterministic test

```bash
CONDA_ENV_NAME=gabm-aire \
WORKING_DIR=/mnt/scratch/$USER/gabm \
HF_MODEL=Qwen/Qwen3-14B \
SIF_IMAGE=/mnt/scratch/$USER/gabm/vllm-openai_v0.11.0.sif \
sbatch scripts/hpc/aire/chat_opinion/run_chat_opinion_concurrency.sh \
  --rounds 8 \
  --n-runs 8 \
  --concurrency 2 \
  --seed-mode fixed \
  --seed 42 \
  --llm-seed 42
```

---

## Monitoring

```bash
squeue --me
JOBID=<jobid>
sacct -j "$JOBID" --format=JobID,State,Elapsed,ExitCode
```

Default logs:

- `LLM-gabm-chat-conc_<jobid>.out`
- `LLM-gabm-chat-conc_<jobid>.err`

Outputs are written under your configured working directory, typically:

- `/mnt/scratch/$USER/gabm/gabm_runs/run_<jobid>[_<label>]`
