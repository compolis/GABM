#!/bin/bash
# =============================================================================
# GABM — server Calder (Leeds HPC) launcher
# =============================================================================
#
# WHAT THIS DOES:
#   1. Loads the necessary modules for activating a conda enviornment.
#   2. Starts a vLLM server on a H200 GPU node within an apptainer container. The vLLM server is loaded with the model specified.
#
# HOW TO RUN IT:
#   1. Download the LLM model you want to use.
#   2. Download a vLLM apptainer sif file to use.
#
# Here is an example command:
# CONDA_ENV_NAME=gabm-calder HF_MODEL=Qwen/Qwen3-14B \
# SIF_IMAGE=/flash-calder/users/${USER}/gabm/${VLLM_SIF} \
# sbatch scripts/hpc/calder/run_server.sh
#
# Launcher controls are set through environment variables:
#   CONDA_ENV_NAME (preferred), HF_MODEL, SIF_IMAGE, CAG_WORKING_DIR, OUTDIR.
# --seed is the seed to use to initilise the LLM
#
# The following are Slurm parameters to request resources and direct output
# "LLM-" job-name prefix is wanted for LLM jobs (Research Computing policy).
#SBATCH --job-name=LLM-gabm-server
#SBATCH --nodes=1
#SBATCH --partition=calder-gpu-hopper
#SBATCH --ntasks-per-node=1
#SBATCH --gpus-per-node=4
#SBATCH --cpus-per-task=32
#SBATCH --mem=256G
#SBATCH --time=01:00:00            
#SBATCH --output=%x_%j.out
#SBATCH --error=%x_%j.err

set -euo pipefail

# set -x causes every command to be echoed into the Slurm output file as it's executed.
set -x

# Strict fail-fast guard for deprecated launcher flags.
UNSUPPORTED_LAUNCHER_FLAGS=()
for arg in "$@"; do
  case "$arg" in
    --conda-env|--conda-env=*|--working-dir|--working-dir=*|--sif|--sif=*|--model|--model=*)
      UNSUPPORTED_LAUNCHER_FLAGS+=("$arg")
      ;;
  esac
done
if [[ ${#UNSUPPORTED_LAUNCHER_FLAGS[@]} -gt 0 ]]; then
  echo "ERROR: unsupported launcher flag(s) for scripts/hpc/calder/run_server.sh: ${UNSUPPORTED_LAUNCHER_FLAGS[*]}" >&2
  echo "       Use environment variables instead:" >&2
  echo "         CONDA_ENV_NAME=<env>   (preferred; CAG_ENV_NAME also supported)" >&2
  echo "         HF_MODEL=<hf/model>" >&2
  echo "         SIF_IMAGE=/path/to/<image>.sif" >&2
  echo "         CAG_WORKING_DIR=/path/to/workdir  (optional)" >&2
  echo "         OUTDIR=/path/to/output            (optional)" >&2
  exit 2
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=/dev/null
source "${SCRIPT_DIR}/variables.sh"

# Default launch settings (override with environment variables).
# Install hf if necessary the download a model
# curl -LsSf https://hf.co/cli/install.sh | bash
# hf download swiss-ai/Apertus-v1.5-8B --local-dir ~/.cache/huggingface/hub/Apertus-v1.5-8B
# hf download swiss-ai/Apertus-v1.5-70B --local-dir ~/.cache/huggingface/hub/Apertus-v1.5-70B
# hf download Qwen/Qwen3-14B --local-dir /scratch-calder/calder-uat/geoagdt/gabm/huggingface/hub/Qwen3-14B

WORKING_DIR="${CAG_WORKING_DIR:-${WORKING_DIR:-${DEFAULT_WORKING_DIR}}}"
MODEL_NAME="${HF_MODEL:-Qwen/Qwen3-14B}"
SIF_IMAGE="${SIF_IMAGE:-}"
SEED="42"


# Check Arguments
CLI_ARGS=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --seed)
      [[ -z "$2" ]] && { echo "Missing value for --seed"; exit 1; }
      SEED="$2"
      shift 2
      ;;
    *)
      CLI_ARGS+=("$1")
      shift
      ;;
  esac
done


echo "=== MODEL_NAME ==="
echo ${MODEL_NAME}

# Load modules
module load calder/hopper
module load cuda/13.3.0
module load nccl/2.29.7-1

echo "=== WORKING_DIR ==="
echo ${WORKING_DIR}

if [[ -z "${SIF_IMAGE}" ]]; then
  SIF_IMAGE="${WORKING_DIR}/${VLLM_SIF}"
fi
MODEL_DIR="${HF_MODEL_DIR:-${WORKING_DIR}/huggingface/hub/${MODEL_NAME##*/}}"
echo "=== MODEL_DIR ==="
echo ${MODEL_DIR}

# Avoid PORT collisions rather than setting PORT=8000
PORT=$((10000 + SLURM_JOB_ID % 50000))
echo "=== PORT ==="
echo ${PORT}

BASE_URL="http://localhost:${PORT}/v1"
REPO_DIR="${SLURM_SUBMIT_DIR}"
cd "${REPO_DIR}"
echo "=== REPO_DIR ==="
echo ${REPO_DIR}

OUTDIR="${OUTDIR:-${WORKING_DIR}/gabm_runs/run_${SLURM_JOB_ID}}"
mkdir -p "${OUTDIR}"
echo "Using OUTDIR=$OUTDIR"
echo "Using SEED=$SEED"

export PYTHONUNBUFFERED=1
export APPTAINERENV_PYTHONUNBUFFERED=1
export APPTAINERENV_CUDA_VISIBLE_DEVICES=$CUDA_VISIBLE_DEVICES

echo "=== Node information ==="
echo "=== GPU Information ==="
nvidia-smi -L
echo "=== CPU Information ==="
lscpu | grep "^CPU(s):"
echo "=== Memory Information ==="
free -h

echo "=== Job details ==="
echo "Job ID: $SLURM_JOBID"
echo "Number of GPUs: $SLURM_GPUS_ON_NODE"
echo "Number of CPUs: $SLURM_CPUS_ON_NODE"

echo "=== Start memory logging ==="
MEMORY_LOG="run_${MODEL_NAME}_${SLURM_GPUS_ON_NODE}_${SLURM_JOBID}.log"
echo "MEMORY_LOG: $MEMORY_LOG"
(
while true
do
  date
  nvidia-smi --query-gpu=index,memory.used,utilization.gpu \
             --format=csv,noheader
  sleep 50
done
) > $MEMORY_LOG &
MONITOR_PID=$!

echo "=== Starting Grace Hopper Production Inference Execution ==="
echo "Assigned Compute Node: $(hostname)"
echo "Visible Slurm GPU Indices: $CUDA_VISIBLE_DEVICES"

echo "=== Start Apptainer ==="

START=$(date +%s)

SERVER_LOG="${OUTDIR}/vllm_server.log"

apptainer exec \
  --cleanenv \
  --nv \
  -B ${WORKING_DIR}:${WORKING_DIR} \
  --env CUDA_HOME=/usr/local/cuda \
  --env CUDACXX=/usr/local/cuda/bin/nvcc \
  --env VLLM_ENABLE_V1_MULTIPROCESSING=0 \
  --env VLLM_BATCH_INVARIANT=1 \
  ${SIF_IMAGE} \
  vllm serve $MODEL_DIR \
  --seed ${SEED} \
  --served-model-name ${MODEL_NAME} \
  --tensor-parallel-size $SLURM_GPUS_ON_NODE \
  --compilation-config.pass_config.fuse_allreduce_rms=false \
  --chat-template-content-format string \
  --gpu-memory-utilization 0.9 \
  --port "${PORT}" \
  > "${SERVER_LOG}" 2>&1 

SERVER_PID=$?

# Shutdown
cleanup() {
  kill "${SERVER_PID}" 2>/dev/null || true
  wait "${SERVER_PID}" 2>/dev/null || true
}
trap cleanup EXIT

# Capture exit code of apptainer vllm serve process
EXIT_CODE=$?


echo "=== End Apptainer ==="
echo "Apptainer exited with code: ${EXIT_CODE}"

echo "=== End memory logging ==="
kill $MONITOR_PID
