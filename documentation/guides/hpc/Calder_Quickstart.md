# Calder Quickstart — run GABM on Calder

This is the copy/paste path for running GABM on Leeds Calder with the canonical
concurrency entrypoint:
[scripts/hpc/calder/run_concurrency.sh](../../../scripts/hpc/calder/run_concurrency.sh).

For shared launcher-contract terminology, see
[HPC_Launcher_Contract.md](HPC_Launcher_Contract.md).

`scripts/hpc/calder/run_concurrency.sh` includes Slurm GPU defaults and fails
fast if no GPU allocation is detected, so wrapper submissions avoid accidental
CPU-context runs.

---

## One-time setup

1. Prepare model cache and SIF under your Calder working directory (typically
   `/flash-calder/users/$USER/gabm`).
2. Clone GABM and create/activate your conda environment.
3. Confirm cluster modules needed by the launcher are available.

See [Running_On_HPC_Systems.md](Running_On_HPC_Systems.md) for broader Leeds
platform notes and setup background.

---

## Smoke-style concurrent run

```bash
CONDA_ENV_NAME=gabm-calder \
WORKING_DIR=/flash-calder/users/$USER/gabm \
HF_MODEL=Qwen/Qwen3-14B \
SIF_IMAGE=/flash-calder/users/$USER/gabm/vllm-openai_v0.33.0.sif \
sbatch scripts/hpc/calder/run_concurrency.sh \
  --n-runs 8 \
  --concurrency 4 \
  --seed-mode increment \
  --seed 42
```

---

## chat_opinion deterministic test

```bash
CONDA_ENV_NAME=gabm-calder \
WORKING_DIR=/flash-calder/users/$USER/gabm \
HF_MODEL=Qwen/Qwen3-14B \
SIF_IMAGE=/flash-calder/users/$USER/gabm/vllm-openai_v0.33.0.sif \
sbatch scripts/hpc/calder/chat_opinion/run_chat_opinion_concurrency.sh \
  --rounds 8 \
  --n-runs 8 \
  --concurrency 4 \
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

- `/flash-calder/users/$USER/gabm/gabm_runs/run_<jobid>`
