<!-- Badges -->
<p align="left">
  <a href="https://github.com/compolis/GABM/blob/main/LICENSE" title="License">
    <img src="https://img.shields.io/github/license/compolis/GABM" alt="License" />
  </a>
  <a href="https://www.python.org/downloads/release/python-31212/" title="Python Version">
    <img src="https://img.shields.io/badge/python-3.12%2B-blue.svg" alt="Python Version" />
  </a>
  <a href="https://compolis.github.io/GABM/" title="Documentation">
    <img src="https://img.shields.io/badge/docs-Sphinx-green" alt="Documentation" />
  </a>
</p>
# GABM: Generative Agent-Based Model

[GABM](https://github.com/compolis/GABM/) is a flexible, extensible [Python](https://www.python.org/) framework for developing agent-based models that use Large Language Model (LLM) services and programs for reasoning. It implements persistent response caching and is designed to reproduce results where possible.

Recent agent-state additions include layered trait modeling support:
- Immutable canonical initial trait values per agent (including the Big Five defaults).
- Mutable base traits that can evolve during simulation.
- Structured trait belief state for self and higher-order beliefs about other agents.
- Trait-state export/import helpers for reproducible checkpoints and replay.
- Person-level name state with explicit assignment support and ONS-backed auto-assignment when no name is provided.

## Features
- Flexible, extensible agent-based modeling with LLMs
- Multi-provider LLM support
- Persistent response caching

## API Keys
You need a `data/api_key.csv` file with your API keys. This file is not included in the repository for security reasons.


Create `data/api_key.csv` yourself in the following CSV format:


You must sign up with each LLM provider to obtain an API key:

- **OpenAI:** Go to [platform.openai.com/signup](https://platform.openai.com/signup) and create an account. After logging in, visit [API Keys](https://platform.openai.com/api-keys) to generate a key. Use `openai` as the API name.
- **DeepSeek:** Register at [deepseek.com](https://deepseek.com/) and follow their documentation to obtain an API key. Use `deepseek` as the API name.
- **Gemini (Google):** Go to [Google AI Studio](https://aistudio.google.com/) and sign in with your Google account. Create a new API key for the Gemini API. Use `genai` as the API name. This key is required for the new `google-genai` package.
- **PublicAI (Apertus):** Sign up at [publicai.co](https://publicai.co/) to get your API key. Use `publicai` as the API name.

You can also add your [Hugging Face](https://huggingface.co/) token for downloading private or gated models:

## Installation
```bash
pip install gabm
```

## Run the Main Program
### Running GABM: Example and LLM Chat Modes

You can run GABM in different modes using a command-line argument. The default mode is `auto`, which runs `chat_opinion` when LLM credentials or `OPENAI_BASE_URL` are configured and otherwise falls back to the original Agent-Based Model (ABM) simulation (`example` mode). The `survey` mode name is retained as a deprecated alias for `chat_opinion`.

#### Run from the command line

- To run in auto mode (default):
    ```bash
    python3 -m gabm
    # or explicitly
    python3 -m gabm --mode auto
    ```
  If you see a `FileNotFoundError` mentioning
  `names_england_wales_ons_male.csv` or
  `names_england_wales_ons_female.csv`, reinstall/upgrade `gabm`
  so package data is included, or pass explicit file paths:
    ```bash
    python3 -m gabm --mode example \
      --ons-male-file /path/to/names_england_wales_ons_male.csv \
      --ons-female-file /path/to/names_england_wales_ons_female.csv
    ```
- To force the classic example simulation:
    ```bash
    python3 -m gabm --mode example
    ```
- To force the simple chat example:
    ```bash
    python3 -m gabm --mode chat
    ```
- To run the chat_opinion example:
    ```bash
    python3 -m gabm --mode chat_opinion
    ```
  This main-entry `chat_opinion` mode is intended as a quick default run.
  For configurable chat_opinion runs (for example custom `ROUNDS`,
  conversation mode, or pairing strategy), use
  `make run-example-chat-opinion` as shown below.

#### Run using the Makefile

The Makefile provides a `run-local` target for convenience. You can pass arguments to the program using the `ARGS` variable:

- To run in auto mode (default):
    ```bash
    make run-local
    # or explicitly
    make run-local ARGS="--mode auto"
    ```
- To force the classic example simulation:
    ```bash
    make run-local ARGS="--mode example"
    ```
- To force the simple chat example:
    ```bash
    make run-local ARGS="--mode chat"
    ```
- To run the chat_opinion example:
    ```bash
    make run-local ARGS="--mode chat_opinion"
    # deprecated alias:
    make run-local ARGS="--mode survey"
    ```

To run the dedicated chat example simulation with ONS-backed names:

```bash
make run-example-chat
```

### Running the Chat Example and Interpreting Results

The chat example creates a small set of people and has them exchange LLM-generated messages in rounds. It is useful for testing:

- LLM provider wiring and model selection
- reproducibility behavior (same seed, with and without cache replay)
- output artifact generation for comparison across runs

Run with defaults:

```bash
make run-example-chat
```

Run with an explicit seed, provider, model, and run ID:

```bash
make run-example-chat SEED=42 LLM_SERVICE=openai LLM_MODEL=gpt-4o-mini RUN_ID=seed42_openai_a
```

Use an OpenAI request seed (best-effort deterministic sampling):

```bash
make run-example-chat SEED=42 LLM_SEED=42 RUN_ID=seed42_openai_seeded_a
```

Force live prompting (disable cache replay):

```bash
make run-example-chat SEED=42 NO_CACHE=1 RUN_ID=seed42_live_a
```

Each run writes outputs to:

- `data/output/examples/chat/<run-directory>/conversation_transcript.txt`
- `data/output/examples/chat/<run-directory>/console_output.txt`
- `data/output/examples/chat/<run-directory>/run_metadata.json`
- `data/output/examples/chat/<run-directory>/prompt_response_cache_delta.jsonl`

The `run_metadata.json` file records key run settings such as seed, provider, model, and whether cache was enabled.
For OpenAI-backed runs, it also records `llm_seed` and any observed `openai_system_fingerprints` values.

Compare two runs:

```bash
make compare-example-chat RUN_A=seed42_openai_a RUN_B=seed42_openai_b
```

Expected behavior:

- With cache replay enabled (default), repeating the same prompts typically yields identical transcripts.
- With `NO_CACHE=1`, prompts are sent live each time, so two same-seed runs may differ.
- For OpenAI live runs, using the same `LLM_SEED` and identical request settings improves reproducibility, but does not guarantee perfect determinism.
- If `openai_system_fingerprints` differs between runs, backend changes may explain output differences.
- Metadata comparison ignores volatile fields such as timestamp and run directory path.

What to expect from a normal run:

- The example creates two `Person` agents and prints their summaries (age, gender, name, interests, values).
- It prints `Participants: <name1> and <name2>` and then runs a 4-round alternating conversation (`Round 1` to `Round 4`).
- With default settings (`openai` + `gpt-4o-mini`), the dialogue is short and natural, focused on finding shared interests.
- You will usually see LLM cache/log lines in console output (for example cache updates and JSONL append confirmations).
- Run artifacts are written under `data/output/examples/chat/<run-directory>/` by default.

If you set `OUTPUT_ROOT=<output-directory>`, run artifacts are written under the `<output-directory>` path you provide.

### Running the Chat + Opinion Example

The chat+opinion example extends the simple chat by tracking each person's opinion of the other over multiple rounds.

Run with defaults:

```bash
make run-example-chat-opinion
```

Run with more rounds:

```bash
make run-example-chat-opinion ROUNDS=12
```

Run a deliberately awkward, high-dissimilarity variant:

```bash
make run-example-chat-opinion ROUNDS=12 CONVERSATION_MODE=awkward PAIRING_STRATEGY=max_dissimilarity CANDIDATE_POOL_SIZE=12
```

Run with custom opinion-drift calibration coefficients:

```bash
make run-example-chat-opinion \
  ROUNDS=8 \
  RUN_ID=calib_mid_normal \
  CONVERSATION_MODE=normal \
  PAIRING_STRATEGY=random \
  QUESTION_BONUS=0.12 \
  POSITIVE_TOKEN_BONUS=0.14 \
  NEGATIVE_TOKEN_PENALTY=0.38 \
  SHARED_INTEREST_CAP=0.18
```

Outputs are written under `data/output/examples/chat_opinion/<run-directory>/` by default:

- `conversation_transcript.txt`
- `console_output.txt`
- `run_metadata.json`
- `opinion_history.json`
- `opinion_change.png`

What to expect:

- Two agents alternate turns for the configured number of rounds.
- A per-round opinion update is computed from conversation signals (for example engagement/affect cues and shared interests).
- Opinion trajectories for `A -> B` and `B -> A` are saved and plotted in `opinion_change.png`.
- `run_metadata.json` includes summary metrics (`initial_mean_opinion`, `final_mean_opinion`, `delta_mean_opinion`, `final_opinion_gap`) and the exact drift config used.

You can override the seed, year, and ONS file paths if needed:

```bash
make run-example-chat SEED=42 YEAR=2026 ONS_MALE=data/input/abm/names_england_wales_ons_male.csv ONS_FEMALE=data/input/abm/names_england_wales_ons_female.csv
```

## Documentation
Full documentation: https://compolis.github.io/GABM/

## Acknowledgements
This project was developed with significant assistance from [GitHub Copilot](https://github.com/features/copilot) for code generation, refactoring, and documentation improvements.

We gratefully acknowledge support from the [University of Leeds](https://www.leeds.ac.uk/). Funding for this project comes from a UKRI Future Leaders Fellowship awarded to [Professor Viktoria Spaiser](https://essl.leeds.ac.uk/politics/staff/102/professor-viktoria-spaiser) (grant reference: [UKRI2043](https://gtr.ukri.org/projects?ref=UKRI2043)).
