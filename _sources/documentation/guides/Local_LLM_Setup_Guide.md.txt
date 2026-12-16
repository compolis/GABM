# Local LLM Setup Guide

This guide describes how to run GABM against a local LLM server.
GABM uses an OpenAI-compatible API surface, so any compatible local backend can
be used (for example Ollama, vLLM, llama.cpp, LM Studio, and others) by setting:

- `OPENAI_BASE_URL` to your local endpoint
- `--model` to the backend's model identifier

The worked example below uses [Ollama](https://ollama.com/), since it is a
common local development path.

## 1) Install local LLM dependencies for GABM

```bash
pip install gabm[llm-local]
```

or:

```bash
pip install -r requirements-local-llm.txt
```

## 2) Install and verify your local backend (worked example: Ollama)

Install Ollama from:

- <https://ollama.com/download>

Verify installation:

```bash
ollama --version
```

If this command fails, finish Ollama installation before continuing.

## 3) Start a local OpenAI-compatible server

Example with Ollama:

```bash
ollama pull qwen3:8b
ollama serve
```

Check from another terminal:

```bash
curl http://127.0.0.1:11434/v1/models
```

If the endpoint returns model JSON, the server is ready.

## 4) Run the chat example against your local endpoint

Set `OPENAI_BASE_URL` to your local endpoint and provide an API key/token string
accepted by the endpoint (for Ollama, a placeholder token such as `ollama` is
typically sufficient):

```bash
OPENAI_BASE_URL=http://127.0.0.1:11434/v1 \
PYTHONPATH=src python3 src/gabm/examples/chat/sim.py \
  --llm-service openai \
  --model qwen3:8b \
  --api-key ollama \
  --seed 42 \
  --year 2026
```

The same `OPENAI_BASE_URL` pattern also applies to:

- `src/gabm/examples/chat/ensembles/similarity_sweep.py`
- `src/gabm/examples/chat_opinion/sim.py`
- `src/gabm/examples/chat_opinion/ensembles/similarity_sweep.py`

### What to expect from a successful run

- Console output includes agent summaries and per-round lines (for example
  `Round 1: ...` through `Round 4: ...` in the default chat example).
- Chat example artifacts are written under
  `data/output/examples/chat/<run-id-or-generated-id>/`.
- Chat-opinion artifacts are written under
  `data/output/examples/chat_opinion/<run-id-or-generated-id>/`.
- Request/response cache entries are appended to
  `data/llm/openai/prompt_response_cache.jsonl` unless `--no-cache` is used.

## 5) Optional: keep local settings in environment variables

For repeated runs, export the endpoint once:

```bash
export OPENAI_BASE_URL=http://127.0.0.1:11434/v1
```

Then use your usual commands while passing a local model name and API key.

## 6) Using another OpenAI-compatible local backend

If you prefer a backend other than Ollama:

1. Start that backend's server.
2. Set `OPENAI_BASE_URL` to its `/v1` endpoint.
3. Use its model identifier in `--model`.

The GABM command shape is unchanged.

## 7) Runtime planning and scaling guidance

For runtime estimation, benchmark logging, and guidance on whether to run
locally, on hosted APIs, on HPC, or on cloud infrastructure, see:

- [experiments/Runtime_Planning_and_Benchmarking.md](./experiments/Runtime_Planning_and_Benchmarking.md)

## Notes

- `OPENAI_BASE_URL` is optional. If omitted, the OpenAI SDK default endpoint is
  used.
- In typical local setups, Ollama runs as a single daemon process. If another
  long-running Ollama workload is active, wait for it to complete before
  starting a new one in the same user/session environment.
- For Hugging Face-hosted local model workflows, see [Hugging_Face.md](./Hugging_Face.md).
