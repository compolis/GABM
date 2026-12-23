# User Guide


## Table of Contents
- [Hosted Documentation](#hosted-documentation)
- [Getting Started](#getting-started)
- [Run the Main Program](#run-the-main-program)
- [Advanced Guides](#advanced-guides)
- [Categorical Attribute Descriptions](#categorical-attribute-descriptions)
- [Agent Concepts and Future Directions](#agent-concepts-and-future-directions)
- [Trait State Modeling](#trait-state-modeling)
- [Managing Logs and Caches](#managing-logs-and-caches)
- [Using LLM Modules](#using-llm-modules)
- [Troubleshooting](#troubleshooting)
- [Additional Resources](#additional-resources)


## Hosted Documentation

The published Sphinx site for the upstream repository is:
- <https://compolis.github.io/GABM/>

If you are working from a fork, the same built documentation is served from:
- `https://<your-github-username>.github.io/<your-repository-name>/`

For example, a fork named `GABM` under user `agdturner` is served at:
- <https://agdturner.github.io/GABM/>


## Getting Started

### Prerequisites

You will either need a local installation of [Conda](https://conda.org/), or [Python](https://www.python.org/) at or above version 3.12. To check your default Python version run:

```bash
python3 --version
```

### Initial set up

There are two main ways: Using Conda, and using Python (venv + pip):

#### Using Conda
[Conda](https://conda.org/) is distributed with [Anaconda](https://www.anaconda.com/), [Miniconda](https://docs.conda.io/en/latest/miniconda.html), or [Miniforge](https://github.com/conda-forge/miniforge). Once Conda is installed, you can set up GABM in a new environment called gabm as follows:

```bash
conda create -n gabm -y
conda activate gabm
conda install python=3.12 -y
pip install gabm==0.8.0
```

You can then check all installed dependencies and create your own requirements file with:

```bash
conda list -e > requirements.txt
```


#### Using Python (venv + pip)

As an alternative to using Conda, you can create a new Python environment called gabm-venv and install gabm from [PyPI](https://pypi.org/) using [Pip](https://pypi.org/project/pip/) as follows:

```bash
python3 -m venv gabm-venv
source gabm-venv/bin/activate  # On Windows: gabm-venv\\Scripts\\activate
pip install --upgrade pip
pip install gabm==0.8.0
```

Once installed you can check installed dependencies and create a requirements file:

```bash
pip freeze > requirements.txt
```


#### Optional: LLM Server Setup

To run simulations locally, start an OpenAI-compatible local LLM
server. To set one up, see
[Local_LLM_Setup_Guide.md](documentation/guides/Local_LLM_Setup_Guide.md).

Recommended default by environment:
- **Local laptop/workstation (single user):** **Ollama**
  (<https://github.com/ollama/ollama>)
- **HPC/shared GPU (multi-user throughput):** **vLLM**
  (<https://github.com/vllm-project/vllm>)

Local: --provider local --model qwen3:8b --base-url http://localhost:11434/v1
HPC: --provider local --base-url http://localhost:8000/v1 (or the endpoint your launcher exposes)

For runtime planning, benchmarking, and guidance on when to use local vs HPC/cloud execution, see [documentation/guides/experiments/Runtime_Planning_and_Benchmarking.md](documentation/guides/experiments/Runtime_Planning_and_Benchmarking.md). For Hugging Face model download/authentication workflows, see [documentation/guides/Hugging_Face.md](documentation/guides/Hugging_Face.md).
For Aire/Calder operational run paths, see:
- [documentation/guides/hpc/Running_On_HPC_Systems.md](documentation/guides/hpc/Running_On_HPC_Systems.md)
- [documentation/guides/experiments/Runtime_Planning_and_Benchmarking.md](documentation/guides/experiments/Runtime_Planning_and_Benchmarking.md)


### Set Up API Keys

Create `data/api_key.csv` with your API keys. For all supported LLM providers (including PublicAI/Apertus), see [API_KEYS.md](API_KEYS.md) for up-to-date details and instructions.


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

## Advanced Guides

For advanced ensemble workflows, hosted-vs-HPC comparisons, and cost-oriented
operational guidance, use:

- [Running Chat Ensembles and HPC Comparisons](documentation/guides/experiments/Running_Chat_Ensembles.md)

In the chat example, participant names are now part of `Person` state:
- If a name is explicitly provided when creating a person, that name is used.
- If no name is provided, `Person` auto-assigns a name from the ONS files (using year of birth and gender).
- The chat simulation reads names directly from each person instance.

### Person Age and Date of Birth Modes

`Person` supports multiple ways to represent age information:

- exact year of birth via `year_of_birth`
- exact age in years via `age`
- age range in years via `age_min` and `age_max`
- full date of birth via `date_of_birth` (Python `datetime.date`)

Only one mode should be provided at initialization time.

When an age range is used, the model stores both bounds and computes a midpoint age for derived fields that require a single value.

Convenience methods:

- `get_age_range()` returns `(age_min, age_max)`
- `has_exact_age()` returns whether exact age is known
- `get_birthday_month_day()` returns `(month, day)` when a full date of birth is known
- `is_birthday(month, day)` checks whether a simulation date matches the person's birthday

### Temporal Precision and Uncertainty

For sub-year simulations (daily or weekly steps), temporal precision matters:

- `date_of_birth` gives highest precision: exact birthday detection is possible.
- `year_of_birth` gives annual precision only: age is known by year, but exact birthday within the year is unknown.
- `age` and `age_min`/`age_max` are coarser snapshots and should be treated as approximations over time.

This is important for high-detail digital-twin use cases (for example homes, workplaces, or neighborhoods) where some residents have exact birth dates and others have only approximate age data.

To support day-level stepping, `Environment` now maintains `current_date` and provides:

- `advance_day(days=..., birthday_callback=...)` to advance simulation calendar time
- `get_birthdays_on(date)` to query birthday matches among active people

Recommended practice for mixed-quality data:

- Use `date_of_birth` when known.
- Use `year_of_birth` when only year is known, and treat birthday timing as uncertain.
- Use `age_min`/`age_max` when only ranges are available and avoid event logic that depends on exact birthday timing.
- For random population generation, trait and interest generation use independent deterministic seeds so each can remain reproducible without introducing accidental coupling.


When you run GABM (e.g., with `python3 -m gabm`), the default behavior is to execute an Agent-Based Model (ABM) simulation. Here's what happens:

### Agent Groups and Opinions

- The simulation creates three groups of agents: Negative, Positive, and Neutral.
- You can configure the number of agents in each group by editing variables at the top of the main script.
- Negative agents start with an opinion of -1.0, Positive agents with 1.0, and Neutral agents with 0.0.

### Communication Rounds

- The simulation runs for several rounds (configurable).
- In each round, agents from the Negative and Positive groups communicate with randomly selected Neutral agents.
- When a Neutral agent communicates, both the Neutral agent and the other agent update their opinions to the average of their current opinions. This models opinion mixing and convergence.


### Output and Visualization

- The simulation logs the state of the environment and the average opinion after each round to `data/logs/run_main.log`.
- After the simulation, a separate boxplot is generated for each opinion topic (negative, neutral, positive), showing the distribution of agent opinions at each round. These plots are saved as `opinions_negative.png`, `opinions_neutral.png`, and `opinions_positive.png` in `data/output`.
- The boxplots help visualize how opinions change and converge over time for each topic. You should see positive and negative opinions mix and converge, while neutral opinions may behave differently depending on the communication rules.
- The `data/logs` directory should contain `run_main.log`.

### Customization

- You can change the number of agents in each group, the number of rounds, and other parameters by editing the main script.
- The random seed is set for reproducibility, so results are consistent across runs unless you change the seed.

This ABM demonstration is very basic and does not use LLMs.


## Categorical Attribute Descriptions

Categorical IDs have distinct enum types and stable numeric values. Their enum
names are code-friendly identifiers; their human-readable descriptions are
defined separately in each attribute module. For example:

```python
from gabm.abm.attributes.education import EDUCATION_DESCRIPTIONS, EducationID
from gabm.abm.environment import Nation

education_id = EducationID.PRIMARY
print(education_id.name)                               # PRIMARY
print(EDUCATION_DESCRIPTIONS[education_id])           # primary
print(Nation().education_descriptions[education_id])  # primary
```

Default descriptions are available in the module's `*_DESCRIPTIONS` dictionary.
Each environment starts with an independent copy of the default gender
descriptions, and each nation also copies the default education and income
descriptions. An injected `Mapping` is retained by reference, allowing
applications to supply their own distinct ID types and codebooks. Direct lookup
of an unmapped ID raises `KeyError`. Unknown numeric IDs can still be
constructed, but have no name or default entry. To retain custom ID types in a
subclass, declare it as `Nation[YourEducationID, YourIncomeID]` and pass its
codebooks as `education_descriptions` and `income_descriptions`. Health and
wealth descriptions can be looked up directly in `HEALTH_DESCRIPTIONS` and
`WEALTH_DESCRIPTIONS` respectively.

Regions are application-specific: define region identifiers, descriptions and
citizen fields in the application rather than using a generic GABM codebook.

`Person` checks that a non-`None` gender ID is present during construction.
If the mapping later loses that ID, `get_gender()` falls back to the ID's string;
for `None`, it returns `"none"`. Gender descriptions still influence name
selection, value generation and similarity calculations.

Other categorical attribute maps use type annotations to associate the map's
ID and attribute types. These annotations help static type checkers; runtime
checks still accept other `GABMID` types for compatibility.


## Agent Concepts and Future Directions

The following are working modelling distinctions, not universal or mutually
exclusive psychological categories. Applications should define their own
constructs and scales rather than assuming that similar names are equivalent.

- **Traits** are relatively stable dispositional tendencies. Stability need
  not mean that a trait is immutable.
- **Interests** concern preferences for or engagement with topics or activities.
- **Values** are guiding priorities about what is important or desirable.
- **Attitudes** are evaluations or orientations toward an object, group or
  issue. Some attitude measures combine several items into an index.
- **Opinions** are positions or judgments about a topic, potentially including
  judgments about other agents or their attributes.
- **Beliefs** concern what an agent takes to be true, whether or not it is
  actually true. A belief can be uncertain or mistaken.
- **Moods** are affective states that can change over time and need not have
  a specific target.
- **Desires or wants** concern outcomes an agent would like to bring about or
  obtain. They may extend beyond needs, but can also relate to them.

These concepts may overlap: a particular opinion, for example, may express a
belief or an attitude. A model should distinguish an **estimate** (such as
"I think Alex's openness is 4") from an **evaluation** (such as "I like Alex's
openness"), and specify what the numbers and scales mean.

GABM currently provides trait, interest, value and opinion representations.
`Person` also has trait-specific self and other perceptions in
`TraitBeliefState`. These are stored separately from base trait state, although
reflection can update a base trait using a self-perception. Higher-order trait
perceptions use an integer order associated with one other agent ID and a
trait ID; they are not a general representation of a chain of distinct agents.
The current `Opinion` is a numeric topic value, not a general nested belief
structure. There are no general-purpose attitude, belief, mood or desire
modules yet.

A possible future direction is to represent agents' beliefs or opinions about
their own and others' traits, interests, values, attitudes or moods, and about
other agents' beliefs or opinions. Such a model would need explicit holders,
subjects and targets, meaning and scales for estimates versus evaluations, and
a strategy for nesting and cycles. This is a design direction, not implemented
general recursion or a commitment to a particular API.


## Trait State Modeling

`Person` now supports layered trait state designed for richer cognitive/social simulations:

- `initial_trait_values`: immutable canonical starting values (includes the Big Five by default).
- `base_traits`: mutable trait values that can evolve during simulation.
- `trait_beliefs`: structured beliefs for:
    - self-trait opinions;
    - first-order opinions about others' traits;
    - higher-order opinions (e.g., another person's opinion of traits).

Trait values are numeric state; descriptions are supplied separately and do not
restrict updates. The default Big Five topic names and descriptions are
available in `TRAIT_TOPIC_NAMES` and `TRAIT_TOPIC_DESCRIPTIONS`, and the
standard value descriptions in `TRAIT_VALUE_DESCRIPTIONS`:

```python
from gabm.abm.attributes.trait import (
    TRAIT_VALUE_DESCRIPTIONS, Trait, TraitTopicID,
)

trait = Trait(TraitTopicID(0), 1)
assert trait.get_description(TRAIT_VALUE_DESCRIPTIONS) == "high"
trait.set_value(1.5)
assert trait.get_description(TRAIT_VALUE_DESCRIPTIONS) is None
assert trait.get_description({1.5: "moderately high"}) == "moderately high"
```

Lookups match values exactly; fractional or custom values need their own
descriptions. Callers may maintain topic-specific mappings when different
traits or applications use different scales.

### Reflection updates

Use `reflect_on_traits()` to move mutable base traits toward self-perceived trait values:

```python
person.set_self_trait_opinion(TraitTopicID(0), 2.0)
person.reflect_on_traits(learning_rate=0.25, seed=123)
```

This keeps initial canonical values unchanged while allowing state evolution in simulation.

### Reproducible trait snapshots

For checkpointing and replay, use:

```python
state = person.export_trait_state()
person.import_trait_state(state)
```

The exported state includes canonical initial values, mutable base traits, and structured trait beliefs.


## Managing Logs and Caches

GABM creates logs and caches (such as prompt/response caches for LLM services and logs for ABM runs) that can grow large over time. Logs for LLM modules are written to `data/logs/llm/`, and logs for ABM runs are written to `data/logs/run_main.log`.

Check these log files for troubleshooting API issues, prompt/response errors, or cache problems. User-friendly ways to tidy up logs and caches and compile data into reproducible research objects are being developed for a future release. More details will be provided as these features are implemented.


## Using LLM Modules

GABM provides unified interfaces for sending prompts to various LLMs and listing available models. Each LLM module exposes a service class with the following functions:
```python
def send(self, api_key, message, model=None):
    """
    Send a prompt to the LLM and return the response object.
    Args:
        api_key (str): The API key for the LLM service.
        message (str): The message to send.
        model (str, optional): The model to use for the request.
    Returns:
        The response object from the LLM.
    """

def list_available_models(self, api_key):
    """
    List available models for the LLM service.
    Args:
        api_key (str): The API key for the LLM service.
    Returns:
        A list of available models.
    """
```

Caching and Logging:
- Responses are cached for reproducibility; repeated prompts return cached results.
- All send/responses are logged for audit and debugging.

Example Usage (where ```<User_API_Key>``` should be replaced with the user's API key for the OpenAI Service):
```python
from gabm.io.llm.openai import OpenAIService
service = OpenAIService()
response = service.send(api_key="<User_API_Key>", message="Hello!", model="gpt-3.5-turbo")
service.list_available_models(api_key="<User_API_Key>")
```

The `data/logs/llm` directory is for log files for each LLM service used.

The `data/llm` directory is for caches of prompts and responses for each LLM service used.


## Troubleshooting

If you encounter errors, check your Python version and that all dependencies are installed. If all versions match the documentation, please peruse [reported issues](https://github.com/compolis/GABM/issues), comment on a relevant open issue or [open an issue](https://github.com/compolis/GABM/issues/new/choose) to request support.


## Additional Resources

- [README.md](README.md)
- [Reported Issues](https://github.com/compolis/GABM/issues)
- [Running on HPC systems](documentation/guides/hpc/Running_On_HPC_Systems.md)
