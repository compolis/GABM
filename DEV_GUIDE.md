# Developer Guide


## Table of Contents
- [Overview](#overview)
- [Hosted Documentation](#hosted-documentation)
- [Planning and Active Workstreams](#planning-and-active-workstreams)
- [Contributing and Communicating](#contributing-and-communicating)
- [Project Directories](#project-directories)
- [Testing](#testing)
- [Network Utilities](#network-utilities)
- [Two-stage Survey Execution](#two-stage-survey-execution)
- [Example Simulations and Reproducibility](#example-simulations-and-reproducibility)
- [Python Package Entry Point](#python-package-entry-point)
- [Makefile Targets](#makefile-targets)
- [Developing Documentation](#developing-documentation)
- [Packaging and Deployment](#packaging-and-deployment)
- [Branch Protection](#branch-protection)
- [Maintainer Guide](#maintainer-guide)
- [Branch and Documentation Deployment](#branch-and-documentation-deployment)
- [GitHub Copilot](#github-copilot)
- [Managing Logs and Caches](#managing-logs-and-caches)
- [Files and Directories Excluded from Version Control](#files-and-directories-excluded-from-version-control)
- [LLM Service Architecture](#llm-service-architecture)
- [Additional Resources](#additional-resources)


## Overview

The GABM developer guide provides guidance for developers and maintainers.

Please follow the [Developer Quick Start Guide](DEV_QUICKSTART.md) to get set up to contribute as a developer.

For the working distinctions between agent concepts and potential future
directions, see [Agent Concepts and Future Directions](USER_GUIDE.md#agent-concepts-and-future-directions)
in the User Guide.

### Opinion state and descriptions

`OpinionTopicID` identifies the topic; `Opinion` holds its current numeric
value. Keep topic names and descriptions separately, and pass an optional
value-description mapping when rendering an opinion:

```python
from gabm.abm.attributes.opinion import Opinion, OpinionTopicID

topic_id = OpinionTopicID(1)
topic_descriptions = {topic_id: "Support for a proposal"}
value_descriptions = {-1: "oppose", 0: "neutral", 1: "support"}
opinion = Opinion(topic_id, 0.5)
assert opinion.get_description(value_descriptions) is None
opinion.set_value(1)
assert opinion.get_description(value_descriptions) == "support"
```

Mappings describe exact values; they do not validate or constrain opinion
updates. Previously, constructible `OpinionTopic`, `OpinionValue`, and
`OpinionValueMap` wrappers were removed. Replace
`Opinion(topic_id, opinion_values, value)` with `Opinion(topic_id, value)`,
and `person.add_opinion(opinion, value)` with `person.add_opinion(opinion)`.
`person.set_opinion(topic_id, value)` now takes a numeric value. Existing
pickles containing removed wrappers or the old `Opinion` layout require
migration; there is no compatibility adapter.

### Trait migration

Replace `Trait(topic_id, trait_values, value)` with `Trait(topic_id, value)`.
`TraitTopic`, `TraitValue` and `TraitValueMap` were removed; use
`TRAIT_TOPIC_NAMES` and `TRAIT_TOPIC_DESCRIPTIONS` for the existing Big Five
catalog and `TRAIT_VALUE_DESCRIPTIONS` for standard level labels. To describe
a trait, pass a value-to-string mapping to `trait.get_description(mapping)`.
Lookup is exact and returns `None` when missing, including for previously
generated custom-value labels. Mappings are descriptive, not validators.

`Person.set_base_trait_value(topic_id, value)` no longer accepts a description,
and supplied trait descriptions are no longer carried by trait state. Maintain
custom mappings outside the trait and supply them when rendering. Topic IDs,
seeded profile values, trait beliefs and numeric snapshot format are unchanged.
Existing pickles containing removed wrappers or the old `Trait` layout require
migration; there is no compatibility adapter. CAG must migrate its adapter
before using this API.


## Hosted Documentation

The published Sphinx site for the upstream repository is:
- <https://compolis.github.io/GABM/>

If you are working from a fork, the same built documentation is served from:
- `https://<your-github-username>.github.io/<your-repository-name>/`

For example, a fork named `GABM` under user `agdturner` is served at:
- <https://agdturner.github.io/GABM/>


## Planning and Active Workstreams

Keep time-bound planning and operational workstream notes out of this guide.
Use these documents instead:

- Planning and proposed scope: [documentation/planning/ROADMAP.md](documentation/planning/ROADMAP.md)
- Reproducibility protocols and run evidence:
  [documentation/reproducibility/REPRODUCIBILITY_QWEN3_14B.md](documentation/reproducibility/REPRODUCIBILITY_QWEN3_14B.md)
- Release decision gates:
  [documentation/release/RELEASE_PREP.md](documentation/release/RELEASE_PREP.md)
- Dated handover snapshots:
  [documentation/handovers/HANDOVER_2026-11-10.md](documentation/handovers/HANDOVER_2026-11-10.md)
- HPC setup and launcher selection:
  [documentation/guides/hpc/Running_On_HPC_Systems.md](documentation/guides/hpc/Running_On_HPC_Systems.md)


## Contributing and Communicating

Please follow the [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

Please communicate by commenting on or raising new issue: [GABM Repository Issues](https://github.com/compolis/GABM/issues).

After forking the [GABM Repository](https://github.com/compolis/GABM) to your own GitHub account. The general workflow for contributing is to:
- Create a new local branch (or checkout a branch created upstream):

```bash
git branch my_feature
git checkout my_feature
```

- Do not commit directly to `main`. Create or switch to a feature branch for
  all changes and merge via PR to keep `main` stable.
- If you accidentally commit locally on `main`, move the commit to a feature
  branch before pushing and reset `main` back to the previous commit.

- Make changes:
  - Keep a single canonical `__version__` declaration in
    `src/gabm/__init__.py`; do not add `__version__` to other modules or
    packages.
  - Keep module docstrings focused on behavior and usage.
  - Update/add/remove tests as appropriate.
  - Run tests.
  - Update the [Change Log](CHANGE_LOG.md) with a summary of your changes.
- Commit changes with a clear message. For example:

```bash
git add .
git commit -m "Clear message that explains changes." 
```

- Ensure tests pass and documentation builds before submitting a Pull Request (PR):

```bash
make test
make docs
```

- Before opening or updating a PR to upstream `main`, update your feature
  branch with the latest `upstream/main` and rerun checks so PR validation
  reflects the current baseline:

```bash
git fetch upstream
git checkout my_feature
git merge upstream/main
make test
make docs
```

- Push to your Fork, For example:

```bash
git push origin my_feature
```

- Open a PR on GitHub to merge your `my_feature` branch into the the `main` branch of the upstream GABM Repository.
  - Use the PR template in [pull_request_template.md](https://github.com/compolis/GABM/blob/main/.github/pull_request_template.md) to record:
    - release-note-ready bullets grouped as Added / Changed / Fixed / Docs / Infra
    - validation commands and outcomes
    - whether [CHANGE_LOG.md](CHANGE_LOG.md) was updated
  - Please refer to any related issues in the PR comments.
- The PR is to be reviewed by maintainers and accepted changes merged in due course.



## Project Directories

The root project directory contains documentation and files needed for building and deploying. The sub-directories include:
- `data/`: For data including log files
- `dist/`: Output directory for built distributions.
- `documentation/`: Authoritative long-form documentation and operational records (for example handovers)
- `docs/`: Sphinx configuration/navigation plus generated build artifacts
- `scripts/`: Utility scripts
- `scripts/analysis/`: Post-processing and analysis utilities, organized by example domain
- `scripts/analysis/chat/`: Analysis helpers for chat/chat_opinion runs and ensemble comparisons
- `scripts/analysis/chat_opinion/`: Calibration and run-summary helpers for chat_opinion
- `src/`: Python source code
- `src/gabm/examples/`: Runnable example simulation modules (source logic lives here)
- `tests/`: Test suite for src
- `tests/src/gabm/examples/`: Tests for example simulation modules
- `tests/scripts/analysis/`: Tests for analysis/post-processing script utilities
- `venv-build-test/`: For temporary virtual environments created for testing.


## Testing

GABM uses [pytest](https://docs.pytest.org/) for unit and integration tests. The unit test suite is located in the `tests/` directory, mirroring the module structure.

### Running Tests

Run most tests with:
  ```bash
  make test
  ```
or:
  ```bash
  pytest
  ```
By default, tests marked as `@pytest.mark.slow` are excluded (see `pytest.ini`). Run slow tests with:

  ```bash
  pytest -m slow
  ```

By default, tests marked as `@pytest.mark.live_llm` are also excluded. These tests require external LLM service access and are not suitable for offline/HPC compute-node default test runs.

Run live external LLM tests with:

  ```bash
  pytest -m live_llm
  ```

### Adding Tests

Please add or update tests when modifying or adding features. Aim for high test coverage to catch regressions and ensure code reliability.

For sustainability and maintainability, functional source code modules are expected to have corresponding tests. In practice, each non-trivial module under `src/gabm/` should have at least one test module under `tests/src/gabm/`.

Mark slow or resource-intensive tests with `@pytest.mark.slow` and set a timeout if needed (e.g., `@pytest.mark.timeout()`).

### Test Data and Fixtures

Store test-only fixture files under `tests/data/` (for example, `tests/data/input/`).

Do not place test fixtures in `data/`, as that directory is intended for runtime/demo inputs and generated logs.

When tests need file-based inputs, prefer paths under `tests/data/` so tests are self-contained and do not depend on mutable runtime data.

For simulation example tests, output artifacts should be written under the corresponding test example directory (for example, `tests/src/gabm/examples/chat/output/`) so output location is explicit and colocated with the tests.

### Local LLM Tests

Tests for local LLMs (e.g., Apertus) are marked as slow and excluded by default as these tests require significant hardware resources (GPU recommended). On CPU-only machines, inference may be extremely slow or impractical.

To run local LLM tests, ensure your environment is suitable and use:
  ```bash
  pytest -m slow
  ```

To run all optional LLM-related tests (local and live external) when your environment supports it, use:
  ```bash
  pytest -m "slow or live_llm"
  ```

## Example Simulations and Reproducibility

Example simulation logic should live in `src/gabm/examples/...` and be importable. Tests should live in `tests/src/gabm/examples/...` and validate reproducibility.

Recommended pattern:
- Put executable simulation logic in `src/gabm/examples/<example_name>/sim.py`.
- Keep tests in `tests/src/gabm/examples/<example_name>/test_sim.py`.
- Expose a callable (for example `run(...)`) from the source simulation module so tests can execute it directly.

### Calibration Workflow Notes

Calibration plans and run-by-run experiment guidance should be documented in
[documentation/planning/ROADMAP.md](documentation/planning/ROADMAP.md) and the
current reproducibility protocol under
[documentation/reproducibility/REPRODUCIBILITY_QWEN3_14B.md](documentation/reproducibility/REPRODUCIBILITY_QWEN3_14B.md).

### Person Naming in Examples

`Person` has name state and assignment logic:
- You can pass `name` directly when constructing a `Person`.
- If `name` is omitted, `Person` auto-assigns a name from ONS male/female CSV tables using age (year of birth) and gender.
- Getter/setter methods are available via `get_name()` and `set_name()`.

For chat examples and similar simulations, prefer wiring naming through model creation rather than assigning names in the example script:
- Pass ONS file overrides into environment-level person creation (`create_random_people(..., ons_male_file=..., ons_female_file=...)`).
- Read names from person instances (`person.get_name()`) in prompts/transcripts.

Default ONS input paths are expected under `data/input/abm/`.

Reproducibility requirements for simulation tests:
- Prefer deterministic behavior by explicitly setting random seeds.
- Avoid hidden randomness from global state; use local RNG objects where practical.
- When generating multiple stochastic dimensions (for example traits and interests), derive separate deterministic seeds to avoid unintended cross-coupling while preserving reproducibility.
- Validate output reproducibility by running the same simulation twice with the same seed and asserting identical outputs.
- Where useful, also assert that changing the seed changes the output.

LLM-specific reproducibility guidance:
- External LLM responses may drift over time, so strict reproducibility should not depend on live external API calls.
- Use prompt/response caches when tests should replay known interactions.
- Local LLM reproducibility tests (for example on HPC) should be marked slow and optional.
- In HPC environments where compute nodes have no external access, avoid requiring external LLM calls in default test runs.
- Some code changes do not require clearing LLM caches; cache clearing should be periodic or intentional (for example, after LLM integration changes).
- Periodically run a cache-cleared LLM verification pass (for example using `make clear-caches` followed by targeted LLM tests) to detect service/API drift.

### Reproducibility Checklist

When adding or updating a simulation example, check the following:
- Simulation logic is in `src/gabm/examples/<example_name>/sim.py` and is importable.
- Test logic is in `tests/src/gabm/examples/<example_name>/test_sim.py`.
- A fixed seed is used for deterministic test runs.
- Independent random streams are used where separate stochastic processes are modeled (for example traits vs interests).
- Running the same simulation twice with the same seed gives identical outputs.
- Changing the seed is tested and expected to change outputs (where randomness is intended).
- Output paths for tests are explicit and under `tests/src/gabm/examples/.../output/` or `tmp_path`.
- Tests do not require external network calls in the default `make test` path.
- LLM-related tests are correctly marked as `slow` and/or `live_llm`.

### Test Workflow

- PRs should pass the test workflow before being merged.
- See `.github/workflows/test.yml` for Continuous Integration (CI) details.

### CI and LLM Drift Checks

The default CI workflow should continue to run `make test` only, excluding `slow` and `live_llm` tests for reliability and portability.

Maintainers should run `make llm-drift-check` periodically and especially in these cases:
- Before cutting a release.
- After changes to LLM service implementations, prompts, model names, or request/response handling.
- After dependency updates that can affect LLM client behavior.

In environments without outbound network access (for example HPC compute nodes), skip drift checks and run them in a suitable connected environment instead.

### Useful pytest markers
- `@pytest.mark.slow`: Marks tests as slow; skipped by default.
- `@pytest.mark.live_llm`: Marks tests that require live external LLM APIs; skipped by default.
- `@pytest.mark.timeout(seconds)`: Fails test if it exceeds the given duration.

### Note on DeprecationWarnings
You may see DeprecationWarnings related to protobuf (e.g., `Type google._upb._message.MessageMapContainer uses PyType_Spec with a metaclass that has custom tp_new`).
These warnings originate from upstream libraries (e.g., Google APIs) and do not affect GABM functionality. They are expected to be resolved in future library updates. Please ignore them unless they cause test failures or runtime errors.


## Network Utilities

`gabm.abm.networks` provides seeded graph builders for stochastic-block,
Erdős–Rényi, Watts–Strogatz, Barabási–Albert, and similarity-weighted
networks, along with structural diagnostics and deterministic component
repair. Builders accept caller-owned node IDs; the stochastic-block and
similarity-weighted variants also accept caller-supplied block labels or
feature rows. Domain-specific attribute selection and research defaults
belong in the application using these utilities.

## Two-stage Survey Execution

`gabm.abm.survey.execute_two_stage_question` is an optional reasoning-then-answer
executor. It accepts exact prompts and an injected
`send(system_prompt, user_prompt, stage)` callable (`stage` is `"reasoning"` or
`"answer"`). It records no agent state and adds no parsing, provider selection,
retries, or caching. Existing `SurveyConversation` behaviour is unchanged.

The required `on_reasoning` callback runs before the answer context is built or
sent, allowing applications to record intermediate state in event order.
`build_answer_system(system_prompt, reasoning)` controls the exact second-call
context; no domain-specific wording is added. Exceptions propagate immediately,
and completed application recording is not rolled back.

For example, this needs no credentials or real respondent data:

```python
from gabm.abm.survey import execute_two_stage_question

recorded = []
result = execute_two_stage_question(
    system_prompt="You are a library visitor.",
    reasoning_prompt="What matters when choosing a reading room?",
    answer_prompt="Choose A: lively or B: quiet.",
    send=lambda system, user, stage: (
        "I prefer quiet spaces." if stage == "reasoning" else "B"
    ),
    build_answer_system=lambda system, reasoning: f"{system}\nNotes: {reasoning}",
    on_reasoning=recorded.append,
)
assert recorded == [result.reasoning]
assert result.answer == "B"
```

Questions, prompt protocols, response validation/scoring, histories, and audit
metadata remain application-owned. This API does not require `Person`
inheritance and is not the mandatory protocol for all surveys.

## Python Package Entry Point

The main entry point for the GABM package is `src/gabm/__main__.py`. This allows the application to be run using:

	python3 -m gabm

This approach is preferred over directly running a script (like `run.py`) as:
  - It enables Python to treat `gabm` as a package, ensuring imports work correctly.
  - It is the standard way to provide a command-line entry point for Python packages.
  - It makes the project ready for distribution and installation.

The `__main__.py` file is executed when you run `python3 -m gabm` from the project root (with `src` on the Python path). If you need to add or change the main application logic, edit `src/gabm/__main__.py`.

Please see the [Python Packaging documentation](https://docs.python.org/3/library/__main__.html) for information about Python packaging.


## Makefile Targets

The root directory contains a [Makefile](https://www.gnu.org/software/make/manual/make.html#Introduction). This is set up to automate tasks using [GNU Make](https://www.gnu.org/software/make). This section explains the rules or targets in the Makefile. Please ensure any changes to the Makefile are platform agnostic.


### Target Chaining, DRY, and Consistency

For maintainability, all Makefile targets that depend on other build steps should use Make's built-in dependency chaining (e.g., `docs-deploy: docs`) rather than manually invoking `$(MAKE)` or shelling out to `make` within a target. This ensures:
- Each target is only responsible for its own logic.
- Consistency: all targets use the same build steps, and changes to one target (like `docs`) automatically propagate to dependents (like `docs-deploy`). The following is a presentation of the Makefile rules/targets:

| Target         | Usage/Description                                                                 |
|--------------- |----------------------------------------------------------------------------------|
| `make help`    | Show available Makefile commands                                                  |
| `make test`    | Run all tests (pytest)                                                            |
| `make docs`    | Build documentation (Sphinx) and clean auto-copied docs assets                    |
| `make docs-make` | Build documentation (Sphinx) *(internal helper; usually invoked via `make docs`)* |
| `make docs-clean` | Remove auto-copied documentation files from docs/                              |
| `make docs-deploy` | Build and deploy documentation to GitHub Pages (defaults to `REMOTE=origin`; override with `REMOTE=<name>` and optional `FORCE=1`) |
| `make docs-deploy-upstream` | Build and force-deploy documentation to the `upstream` remote `gh-pages` branch |
| `make clean`   | Remove build/test artifacts and Python caches                                     |
| `make clear-caches` | Delete all LLM caches and model lists (for a clean slate)                    |
| `make llm-drift-check` | Clear caches and run live LLM integration tests (for periodic drift checks) |
| `make git-clean` | Clean up merged local branches and prune deleted remotes                        |
| `make git-prune-local` | Delete local branches merged into `main` (keeps `main` and `gh-pages`) |
| `make git-prune-origin` | Delete `origin/*` branches merged into `origin/main` (keeps `origin/main` and `origin/gh-pages`) |
| `make git-sync`    | Sync main branch with upstream                                                    |
| `make git-sync-feature BRANCH=release/0.2.0` | Sync and rebase a feature/release branch onto main     |
| `make setup-llms` | Run onboarding/setup for all LLMs (API key check, model lists, cache init)     |
| `make release VERSION=x.y.z BRANCH=release/x.y.z` | Tag and push a release (platform-agnostic)     |
| `make github-release-draft VERSION=x.y.z REPO=owner/repo` | Create a draft GitHub Release from an existing remote tag |
| `make delete-release VERSION=x.y.z` | Delete a release tag locally and on remotes (origin, upstream) |
| `make build`    | Build a distribution package for PyPI (python -m build)                            |
| `make build-test` | Build and test install the package in a fresh venv                               |
| `make pypi-release` | Upload the built package to PyPI (twine upload dist/*)                         |
| `make testpypi-release` | Upload the built package to TestPyPI (twine upload --repository testpypi dist/*) |
| `make bump-version` | Bump the project version everywhere (patch by default; use `make bump-version part=minor` or `part=major` for other bumps). Uses bump2version and updates all relevant files. |
| `make run-local` | Run gabm using local source (PYTHONPATH=src) |
| `make run-installed` | Run gabm using installed package |
| `make run-example-chat` | Run the chat example simulation with ONS-backed names from `data/input/abm/` |
| `make compare-hpc-chat-runs RUN_A=... RUN_B=...` | Compare two HPC chat run directories via transcript/metadata/cache hashes |
| `make summarize-hpc-concurrency INPUTS='...'` | Generate markdown rows from `launcher_summary.log` files |
| `make report-hpc-chat-runs INPUTS='...' [OUTPUT=...]` | Generate a single markdown reproducibility report for multiple HPC runs |


`make help` is the canonical user-facing command list. Some helper targets (for example `docs-make` or `pypi-prep`) exist for dependency chaining and are typically invoked by higher-level targets.

All Python scripts used by Makefile targets are in the `scripts/` directory and are named consistently with their Makefile targets (e.g., `make docs-clean` runs `scripts/dev/docs-clean.py`).

The `delete-release` target automates deleting a release tag locally and on both remotes (origin, upstream).

Please refer to the Makefile for full details.


## Developing Documentation

Documentation now follows a split model:

- `documentation/` contains maintained long-form project documentation.
- `docs/` is the Sphinx build/navigation surface.
- Root Markdown files remain as compatibility entry points during migration.

Where to place new documentation:

- Put authored/maintained narrative content in `documentation/` (for example handovers, process notes, research notes).
- Keep Sphinx structure/navigation and generated content in `docs/`.
- Only add new root-level Markdown docs when needed for compatibility or high-visibility entry points.

Key markdown files and documentation entry points:
  - [README.md](README.md): A general [README](https://en.wikipedia.org/wiki/README) that links to much of the documentation outlined below including the developer and user guides. It is included in the Sphinx documentation and forms the basis for the main Sphinx documentation page.
  - [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md): Provides details on expected behavior of developers and reporting procedures.
  - [USER_GUIDE.md](USER_GUIDE.md): Provides step-by-step instructions for users to get set up, and should provide guidance for using GABM.
  - [DEV_QUICKSTART.md](DEV_QUICKSTART.md) Provides step-by-step instructions for developers to get set up for contributing to GABM development.
  - [DEV_GUIDE.md](DEV_GUIDE.md): Explains how to contribute to GABM as a developer. It provides details about project structure, and workflow guidance.
  - [API_KEYS.md](API_KEYS.md): Explains how to create a file containing API keys for communicating with LLMs.
  - [CHANGE_LOG.md](CHANGE_LOG.md): Document to describe changes and updates.
  - [documentation/planning/ROADMAP.md](documentation/planning/ROADMAP.md): Document to outline planned features and future development goals.
  - [documentation/history/DEVELOPMENT_HISTORY.md](documentation/history/DEVELOPMENT_HISTORY.md): Document about development, milestones, and reflections.
  - [documentation/publication/JOSS_SUBMISSION.md](documentation/publication/JOSS_SUBMISSION.md): JOSS submission planning notes.

- If you add a new Markdown file in the root directory, please update entries in `scripts/dev/docs_assets.py` (`DOC_FILES`) and `docs/index.md` Project Documents so Sphinx includes them.

Documentation-organization approach (aligned with ClimateAction-GABM direction):
- Prefer [documentation/README.md](documentation/README.md) as the primary authored-docs home.
- Use `docs/index.md` as the Sphinx build/navigation surface.
- Keep root-level canonical files during transition to avoid breaking existing links/workflows.
- Add new operational snapshots as dated files (for example handovers), and include them in `docs/index.md`.
- Migrate in stages by topic rather than doing a one-shot file move.


### Sphinx Documentation

To build run:

```bash
make docs
```

- This effectively runs `scripts/dev/docs.py` to copy key documentation files from the project root to the `docs/` directory and pre-process them for Sphinx builds.

**Note on Sphinx/MyST Documentation Warnings:**

When building the documentation with [Sphinx](https://www.sphinx-doc.org/) and [MyST](https://mystmd.org/), you may see warnings like:

  Document headings start at H2, not H1 [myst.header]
  document isn't included in any toctree [toc.not_included]
  duplicate object description ... use :no-index: for one of them
  WARNING: Field list ends without a blank line; unexpected unindent. [docutils]
  'myst' cross-reference target not found: ... [myst.xref_missing]

These warnings are common with Sphinx/Autosummary/MyST and do not affect the rendered documentation if the HTML output looks correct. In particular, `myst.xref_missing` means that a Markdown/MyST cross-reference (for example ``{ref}`target` ``) could not be resolved. If the documentation renders correctly and the missing reference is not critical, these can be safely ignored. You can safely ignore all these warnings unless the formatting in the HTML output is incorrect or a critical feature is missing.


Preview the Sphinx documentation by opening `docs/_build/html/index.html` in a [Web browser](https://en.wikipedia.org/wiki/Web_browser).

To deploy the Sphinx Documentation run:

```bash
make docs-deploy
```

This should deploy/update the `gh-pages` branch on your origin Fork. If your Fork uses the `gh-pages` branch for [GitHub Pages](https://docs.github.com/en/pages), then the documentation should update there.

To deploy to a different remote, pass `REMOTE`:

```bash
make docs-deploy REMOTE=upstream FORCE=1
```

Or use the dedicated target for upstream force deployment:

```bash
make docs-deploy-upstream
```

If it all looks good. Please submit a PR to incorporate documentation changes into main. A maintainer will subsequently update the upstream repository gh-pages branch.

#### Sphinx API Documentation and Autosummary


GABM uses Sphinx with the autosummary extension to generate API documentation for all major modules. Keep the top-level API Reference toctree in `docs/index.md` at package level for readability; detailed module, class, and function discovery is through the autosummary drill-down pages. To document new modules:

- Import the new module in the appropriate `__init__.py` file so Sphinx can discover it (e.g., add `from .my_module import *`).
- Ensure the module is reachable through its package's autosummary drill-down pages rather than adding it directly to the top-level API Reference toctree.
- Pages in `docs/_autosummary/` are generated by autosummary. Selected package-level stubs are intentionally tracked in git to keep API sidebar and package drill-down navigation stable across builds.
- When the API structure changes, regenerate and commit the relevant stubs. Continue to ignore the built output in `docs/_build/`.
- If you remove or rename modules, update the `__init__.py` imports and check the package's generated drill-down navigation. Update the top-level list only when its packages change.
- You may delete stale `.rst` files in `_autosummary` if they are no longer referenced.
- For fixed numeric identifier types (for example `*ID` classes under `src/gabm/abm/attributes/`), prefer enum-backed in-class declarations (e.g., `UNKNOWN = 0`, `PRIMARY = 1`, ...) instead of post-class constant assignment. With `autodoc_member_order = "bysource"` in `docs/conf.py`, this keeps autosummary member lists in declaration/numeric order.

Preview the Sphinx documentation by opening `docs/_build/html/index.html` in a web browser.

### Maintaining categorical attributes

When adding or changing a fixed categorical attribute:

- Keep existing numeric ID values stable and declare a distinct enum-backed ID
  type. Add an explicit entry for each declared member to the module's
  `*_DESCRIPTIONS` dictionary; descriptions may contain spaces and punctuation.
- Gender, education, income, health and wealth use their descriptions
  dictionaries directly:
  `Environment` accepts `gender_descriptions`, while `Nation` also accepts
  `education_descriptions` and `income_descriptions` and preserves their
  independent ID types. Employment currently constructs a default map from
  its dictionary and specializes `GABMAttributeMap` with the matching ID and
  attribute types. Applications define their own region codebooks.
- Update the tests to check the declared IDs, description coverage and
  ordering, description lookups, and separation from other ID types. Preserve existing
  descriptions and undefined-ID behavior unless a behavior change is intended.

The generic annotations help static type checkers; they do not enforce a
specific ID domain at runtime. Maps retain the supplied dictionary as backing
storage, iterate over attribute values, and allow undefined integer IDs to be
constructed without adding them to a default map.


## Packaging and Deployment

The following files and directories are essential for building, testing, and distributing the GABM package:
- **pyproject.toml**: Declares build system requirements and project metadata. Required for modern Python packaging (PEP 517/518).
- **setup.cfg**: Contains static package metadata and configuration for setuptools, such as:
	- Package name, version, author, and description
	- Python version requirements
	- Entry points (e.g., console_scripts)
	- Classifiers and other options
	This file is preferred over setup.py for static, declarative configuration.
- **MANIFEST.in**: Informs setuptools which additional files (beyond Python modules) to include in the source distribution (sdist). This should be updated so users who install from source get all necessary files.
- **requirements.txt**: Lists pinned dependencies for end users (used by pip install -r requirements.txt).
- **requirements-dev.txt**: Lists development dependencies (testing, linting, docs) with version ranges for contributors.
- **dist/**: Output directory for built distributions (.tar.gz and .whl files) after running the build process.
- **src/gabm.egg-info/**: Metadata directory created by setuptools during build. Contains information about the package (version, dependencies, etc.). Safe to delete; will be recreated as needed.
- **venv-build-test/**: Temporary, Git-ignored virtual environment created by `make build-test` for testing the built package in isolation. This can be safely deleted after testing.


## Branch Protection

[GitHub Actions](https://github.com/features/actions) workflows are used to help manage Pull Requests (PRs):
- `.github/workflows/test.yml` automatically runs `make test` on PRs to the main branch.
- `.github/workflows/docs-deploy.yml` builds documentation for the gh-pages branch and is for automated docs deployment.

PRs to the [GABM Repository main branch](https://github.com/compolis/GABM/tree/main) must pass the test workflow before merging.

The gh-pages branch is protected from deletion.


## Maintainer Guide

This section is aimed at developers that are maintainers. Developers that are not maintainers are requested to refrain from publishing releases to PyPI so maintainers can ensure project integrity and security.


### Release process

A Git tag identifies a commit; a GitHub Release is a separate page with notes;
and a PyPI publication is a separate package upload. None of these steps
automatically performs the others. Maintainers should:

1. **Prepare the release on a feature branch.** Update `CHANGE_LOG.md` with the
   version and release notes. Run `bump2version --no-tag --list patch` (or
   `minor` / `major`) to update the files listed in `.bumpversion.cfg` and
   create the configured version commit without creating a premature tag.
   Review, commit any remaining changes, push, and merge through a PR. Sync
   local `main` with the intended merged release commit.

   `make bump-version` instead creates both a commit **and a local tag**.
   If that tag predates the final release commit, inspect it carefully: the
   release target will stop rather than move it. Never overwrite or delete a
   published tag without a separate, deliberate recovery decision.

2. **Validate.** Run `make test`, `make docs`, and `make build-test`. The
   build-test target builds distributions and verifies installation and import;
   it does not run the test suite. Resolve failures before release.

3. **Tag the merged commit.** Start with a clean worktree and create the local
   release branch, substituting the intended version:

   ```sh
   git switch main
   git switch -c release/X.Y.Z
   make release VERSION=X.Y.Z BRANCH=release/X.Y.Z
   ```

   The target requires an existing local branch, syncs and rebases it onto
   `main`, and pushes an annotated tag to **both** `origin` and `upstream`.
   It reuses an existing local tag only when it points to the release commit;
   conflicting local or remote tags cause an error rather than being moved.
   A push can still fail after another remote has succeeded; inspect both
   remotes before retrying. The target does not push the branch, create a
   GitHub Release, or publish to PyPI.

4. **Draft the GitHub Release.** With `gh` installed and authenticated for
   the intended repository, run:

   ```sh
   make github-release-draft VERSION=X.Y.Z REPO=compolis/GABM
   ```

   Select `REPO` explicitly: a release on the upstream repository does not
   create one on a fork. The target requires the tag to exist in that
   repository, creates a **draft** with generated notes, and does not upload
   assets. Review the notes against `CHANGE_LOG.md`, then publish the draft
   deliberately in GitHub. For an already-tagged version such as 0.8.0, use
   this step directly; do not rerun tagging just to create a release page.

5. **Publish to PyPI.** Optionally run `make testpypi-release` and validate an
   installation from TestPyPI first. Then run `make pypi-release` with the
   appropriate PyPI credentials. Both targets build and upload packages;
   publishing is a separate, irreversible operation.

6. **Verify.** Check the tag on both remotes with
   `git ls-remote --tags origin "refs/tags/vX.Y.Z"` and the same command for
   `upstream`; verify the GitHub Release, the PyPI page and an installed
   `gabm==X.Y.Z`, and the published documentation if it changed.

To help recover from accidental corruption, template copies of the main packaging metadata files are provided:

- `setup.cfg.template`
- `pyproject.toml.template`

If you need to reset `setup.cfg` or `pyproject.toml`, copy these templates over the originals.

**Note:** These templates should be updated if you make structural changes to the originals. Bear in mind that the originals are processed to insert the dependency requirements from requirements.txt.


For more details, see the [Python Packaging User Guide](https://packaging.python.org/).


### Branch and Documentation Deployment

Sphinx documentation is built and deployed using `make docs-deploy` (default remote: `origin`). If no local or remote `gh-pages` branch exists yet, the deploy script bootstraps one automatically (as an orphan branch) on first deploy. To deploy to a different remote, run `make docs-deploy REMOTE=<remote-name>`. To force-deploy to upstream, use either `make docs-deploy REMOTE=upstream FORCE=1` or `make docs-deploy-upstream`. Force push should be done with care, as it replaces branch history.
The deployment script also writes a `.nojekyll` marker at the `gh-pages` root so GitHub Pages serves Sphinx underscore paths such as `_static/`.

When deploying documentation with `make docs-deploy`, you may encounter an error like:

```
fatal: 'gh-pages' is already used by worktree at '/tmp/gh-pages-xxxx...'
```

This occurs if a previous deployment left a lingering worktree directory for the `gh-pages` branch. The deployment script should automatically check for and remove any existing worktree before adding a new one. If you encounter this error, manually remove the worktree:

```
git worktree remove /tmp/gh-pages-xxxx...
```

For more details, see the comments in the Makefile and the deployment script.

## Archiving Historical Notes

To keep root-level documentation focused on active guidance:

- Keep current/active operational and developer guidance in root markdown files.
- Move time-bound snapshots (for example handover notes, dated experiment summaries, or superseded one-off runbooks) into [archive/HANDOVER_2026-10-30.md](archive/HANDOVER_2026-10-30.md).
- Mirror archived markdown files in `docs/archive/HANDOVER_2026-10-30.md` when they should appear in built Sphinx documentation navigation.
- If preserving old links is useful, keep a short root-level stub page that points to:
  - the active guide, and
  - the archived snapshot.

## GitHub Copilot

Using [GitHub Copilot](https://github.com/features/copilot) for [vibe coding](https://en.wikipedia.org/wiki/Vibe_coding), can help with understanding workflows and developing documentation, code and tests.

GitHub Copilot uses limited context and the chat context does not currently persist between sessions. As a result, it is good to develop/update documentation along with changes. GitHub Copilot can be asked to read the [README](README.md) and [Developer Guide](DEV_GUIDE.md) at the start of a session so as to be more context aware and provide better support.


## Managing Logs and Caches

Logs and caches (including prompt/response caches for LLM services) are generated during development and use. These files can become large. Typically they are not committed to the repository.

Project Python scripts use Python logging and write logs to:

	data/logs/docs/         # Documentation logs
	data/logs/llm/          # LLM module logs (OpenAI, DeepSeek, GenAI, etc.)

Each Python script and LLM module has its own log file to help:
- Debug issues with documentation builds, asset copying, or LLM API calls
- Review script actions and errors

Logging levels can be adjusted as needed.

If you encounter problems, please check relevant log files for details.


## Files and Directories Excluded from Version Control

Certain files and directories are intentionally excluded from the repository via `.gitignore` to keep the project clean and secure:

- `data/logs/` — All log files generated by scripts and modules (can be large and environment-specific)
- `data/llm/*/prompt_response_cache.pkl` — LLM response cache files
- `data/api_key.csv` — API keys (never commit secrets)


## LLM Service Architecture

GABM uses a class architecture for integrating LLM services. All LLM modules (OpenAI, GenAI, DeepSeek, PublicAI, etc.) subclass a shared LLMService base class, which provides:
- Generic caching and logging for prompt/response pairs
- Consistent file naming and path management
- Centralized error handling and environment variable setup
- Model list writing utilities

To add a new LLM service:
- Create a new class (e.g., MyLLMService) that subclasses LLMService.
- Implement the send and list_available_models methods.
- Use the base class helpers:
  - _pre_send_check_and_cache for API key, cache, and env setup
  - _call_and_cache_response for error handling and caching
  - _write_model_list for model list output

Example:
```Python
class MyLLMService(LLMService):
    SERVICE_NAME = "myllm"
    def send(self, api_key, message, model="default-model"):
        cached = self._pre_send_check_and_cache(api_key, message, model)
        if cached is not None:
            return cached
        cache_key = (message, model)
        def api_call():
            # Actual LLM API call here
            return myllm_client.send(model=model, prompt=message)
        return self._call_and_cache_response(api_call, cache_key, message, model, api_key)
```


## Additional Resources

- [Hugging_Face.md](documentation/guides/Hugging_Face.md) — for details on obtaining and using local Apertus and other Hugging Face models
