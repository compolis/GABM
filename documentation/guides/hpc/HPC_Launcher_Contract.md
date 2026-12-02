# HPC Launcher Contract (Aire + Calder)

This page defines the shared launcher interface we want across:

- [scripts/hpc/aire/](../../../scripts/hpc/aire/)
- [scripts/hpc/calder/](../../../scripts/hpc/calder/)

Use this as the contract reference for operator-facing docs.

---

## Status in GABM

The launchers and helper scripts are now aligned to this contract:

- Per-cluster defaults are centralized in
  [scripts/hpc/aire/variables.sh](../../../scripts/hpc/aire/variables.sh) and
  [scripts/hpc/calder/variables.sh](../../../scripts/hpc/calder/variables.sh).
- Recommended direct entrypoint on Aire:
  [scripts/hpc/aire/chat/run_chat_concurrency.sh](../../../scripts/hpc/aire/chat/run_chat_concurrency.sh).
- Canonical wrapper entrypoints exist:
  [scripts/hpc/aire/run_concurrency.sh](../../../scripts/hpc/aire/run_concurrency.sh) (Aire compatibility wrapper) and
  [scripts/hpc/calder/run_concurrency.sh](../../../scripts/hpc/calder/run_concurrency.sh) (Calder primary generic entrypoint).
- Wrapper entrypoints include Slurm defaults and fail fast when no GPU
  allocation is detected, to avoid accidental CPU-context submissions.
- Launchers and Calder helper scripts reject deprecated launcher flags with
  fail-fast errors and require launcher controls via environment variables.

---

## Target shared contract

### Launcher controls (environment variables)

- `CONDA_ENV_NAME`
- `HF_MODEL`
- `SIF_IMAGE`
- `OUTDIR` (optional)

`CONDA_ENV_NAME` is the only supported conda-environment selector for launcher
execution.

Optional cluster-specific variable:

- `WORKING_DIR` (optional)

### Simulation controls (CLI flags after script path)

Examples:

- `--example`
- `--year`
- `--rounds`
- `--seed`
- `--n-runs`
- `--concurrency`
- `--seed-mode`
- `--use-cache`

### Deprecated launcher flags (rejected with fail-fast error)

- `--conda-env`
- `--working-dir`
- `--sif`
- `--model`

---

## Submission shape

```bash
CONDA_ENV_NAME=<env> \
HF_MODEL=<hf/model> \
SIF_IMAGE=/path/to/vllm-image.sif \
sbatch scripts/hpc/<cluster>/run_concurrency.sh [simulation flags...]
```

Where `<cluster>` is `aire` or `calder`.

Recommended direct Aire submission:

```bash
CONDA_ENV_NAME=<env> \
HF_MODEL=<hf/model> \
SIF_IMAGE=/path/to/vllm-image.sif \
sbatch scripts/hpc/aire/chat/run_chat_concurrency.sh [simulation flags...]
```

---

## Related guides

- [Running_On_HPC_Systems.md](Running_On_HPC_Systems.md)
- [Aire_Quickstart.md](Aire_Quickstart.md)
- [Calder_Quickstart.md](Calder_Quickstart.md)
