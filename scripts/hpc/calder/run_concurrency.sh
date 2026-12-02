#!/bin/bash -l
#
# Canonical Calder concurrency entrypoint.
# Backward-compatible wrapper to the chat concurrency launcher.
#
# Keep SBATCH defaults here as well because Slurm only reads directives from the
# submitted script (not scripts exec'd by it). Without these, users submitting
# this wrapper can accidentally run without GPU resources.

#SBATCH --job-name=LLM-gabm-chat-conc
#SBATCH --partition=calder-gpu-hopper
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --gpus-per-node=4
#SBATCH --cpus-per-task=32
#SBATCH --mem=256G
#SBATCH --time=12:00:00
#SBATCH --output=%x_%j.out
#SBATCH --error=%x_%j.err

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BASE_SCRIPT="${SCRIPT_DIR}/chat/run_chat_concurrency.sh"
if [[ -n "${SLURM_SUBMIT_DIR:-}" ]]; then
  SUBMIT_BASE_SCRIPT="${SLURM_SUBMIT_DIR}/scripts/hpc/calder/chat/run_chat_concurrency.sh"
  if [[ -f "$SUBMIT_BASE_SCRIPT" ]]; then
    BASE_SCRIPT="$SUBMIT_BASE_SCRIPT"
  fi
fi

if [[ ! -f "$BASE_SCRIPT" ]]; then
  echo "Missing base script: $BASE_SCRIPT" >&2
  exit 1
fi

# Fail fast when no GPU resources are allocated to avoid opaque vLLM failures.
if [[ -n "${SLURM_JOB_ID:-}" ]]; then
  if [[ -z "${SLURM_GPUS_PER_TASK:-}" && -z "${SLURM_GPUS_ON_NODE:-}" && -z "${SLURM_JOB_GPUS:-}" ]]; then
    echo "ERROR: No GPU allocation detected for this Slurm job." >&2
    echo "       Submit with GPU resources (for example --partition=calder-gpu-hopper --gpus-per-node=4)," >&2
    echo "       or submit scripts/hpc/calder/chat/run_chat_concurrency.sh directly." >&2
    exit 2
  fi
fi

exec "$BASE_SCRIPT" "$@"
