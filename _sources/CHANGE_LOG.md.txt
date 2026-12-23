# Change Log

A summary of changes are documented in this file.

## [Unreleased]

## [0.9.0] 2026-12-23
- **Breaking: removed empty core environment module.**
  `gabm.core.environment` was a docstring-only placeholder and can no longer be
  imported. The simulation environment remains in `gabm.abm.environment`.
- **Breaking: trait state and descriptions.** Removed `TraitTopic`,
  `TraitValue` and `TraitValueMap`. Construct `Trait(topic_id, value)` and pass
  an external value-description mapping to `trait.get_description(mapping)`.
  Mappings describe exact values and do not restrict updates. Use
  `TRAIT_TOPIC_NAMES`, `TRAIT_TOPIC_DESCRIPTIONS` and
  `TRAIT_VALUE_DESCRIPTIONS` for the Big Five metadata and standard levels.
  `Person.set_base_trait_value` no longer accepts a description. Previously
  attached custom and generated descriptions must be maintained externally;
  unmatched values now have no description instead of a generated label.
  Old pickles containing removed wrappers or the old trait layout need migration.
- **Breaking: opinion state and descriptions.** Removed `OpinionTopic`,
  `OpinionValue` and `OpinionValueMap`. Construct an opinion as
  `Opinion(topic_id, value)` and keep topic metadata and value-description
  mappings separately. `get_description(mapping)` uses exact lookup and returns
  `None` for an undescribed value; mappings do not validate or restrict values.
  `Person.add_opinion` now accepts only the opinion, and `set_opinion` accepts a
  numeric value. Integer and fractional values are supported. Historical
  pickles of removed classes or the previous opinion state need migration.
- **Breaking: application-owned regions.** Removed the generic
  `gabm.abm.attributes.region` codebook, `Nation.region_map`, and
  `Citizen.region_id`. Applications can define their own region identifiers,
  descriptions and citizen fields. Parameters after the removed positional
  slots in `Nation` and `Citizen` must now be passed by keyword.
- **Breaking: health and wealth descriptions.** Removed `Health`, `HealthMap`,
  `Wealth` and `WealthMap`, including the `wealth_map` compatibility property.
  Look up `HealthID` and `WealthID` directly in `HEALTH_DESCRIPTIONS` and
  `WEALTH_DESCRIPTIONS`. Copy a dictionary before customizing it if changes
  should not affect the shared defaults.
- **Breaking: gender description mappings.** Removed `Gender` and `GenderMap`.
  `Environment` and `Nation` take `gender_descriptions` instead of `gender_map`.
  Replace `environment.gender_map[id].description` with
  `environment.gender_descriptions[id]`. Supplied mappings remain live and
  defaults are copied per environment. `Person` still validates gender IDs on
  construction and falls back to the ID string if its description is missing
  later; mapping errors are no longer silently suppressed.
- **Breaking: income description mappings.** Removed `Income` and `IncomeMap`.
  `Nation` now takes `income_descriptions` instead of `income_map` and exposes
  income IDs directly mapped to strings. Replace
  `nation.income_map[id].description` with `nation.income_descriptions[id]`.
  Supplied mappings remain live; defaults are copied for each nation. Custom
  subclasses should use `Nation[EducationIDType, IncomeIDType]` and pass their
  codebooks to the parent constructor.
- **Breaking: education description mappings.** Removed `Education` and
  `EducationMap`. `Nation` now takes `education_descriptions` instead of
  `education_map` and exposes one mapping of education IDs directly to strings.
  Replace `nation.education_map[id].description` with
  `nation.education_descriptions[id]`. Supplied mappings remain live; defaults
  are copied for each nation. Custom subclasses must pass their own typed
  education descriptions and update their parent constructor call.
- **Release workflow.** Clarified version, tag, GitHub Release, and PyPI
  publishing steps. The release tag command now reports missing branches and
  conflicting tags, reuses matching local tags, and checks both remotes before
  pushing. Added an explicit target for creating draft GitHub Releases.

## [0.8.0] 2026-12-22
- **Categorical attribute descriptions.** Defined explicit ID-to-description
  catalogs and construct the default education, employment, gender, health,
  income, region, and wealth maps from them. Existing numeric IDs and
  descriptions are unchanged.
- **Typed attribute maps.** Added generic ID and value annotations to the
  attribute and map base classes and their categorical specializations.
  Education, income, and region attributes can be typed with distinct
  application-specific ID types. Existing runtime ID checks and value
  iteration behavior remain unchanged.
- **Wealth map lookup.** Initialized the shared map storage so inherited
  lookup and iteration work on `WealthMap`, while retaining the existing
  `wealth_map` dictionary interface.
- Added regression tests and user-guide documentation for attribute
  descriptions, map typing, compatibility, and undefined enum IDs.

## [0.7.0] 2026-12-07
- **Safer branch cleanup workflow.** Added Makefile preview targets
  `git-prune-local-preview` and `git-prune-origin-preview` so merged-branch
  candidates can be inspected before deletion. Updated
  [DEV_GUIDE.md](DEV_GUIDE.md) to document preview-first cleanup and to state
  explicitly that changes should be made on feature branches and merged via PR
  (no direct commits to `main`) to keep `main` stable.
- **gh-pages deploy reliability and asset serving notes.** Documented in
  [DEV_GUIDE.md](DEV_GUIDE.md) that `make docs-deploy` can bootstrap a
  missing `gh-pages` branch and should write a `.nojekyll` marker at the
  published root so GitHub Pages serves Sphinx underscore paths such as
  `_static/`.
- **Docs deployment target naming cleanup.** Renamed Makefile docs deployment
  targets to `docs-deploy` / `docs-deploy-upstream` and removed the old
  `gh-pages-deploy` / `gh-pages-deploy-upstream` targets. Updated
  [DEV_GUIDE.md](DEV_GUIDE.md) accordingly.
- **Docs deploy script rename.** Renamed `scripts/dev/gh-pages-deploy.py` to
  `scripts/dev/docs-deploy.py` and updated Makefile deployment targets to call
  the new script path.
- **Python file metadata cleanup.** Removed per-file `# Metadata`,
  `__author__`, and `__copyright__` declarations from Python source, scripts,
  and tests; updated the pull request template checklist accordingly.
- **Git target naming consistency.** Renamed Makefile `sync` and
  `sync-feature` targets to `git-sync` and `git-sync-feature` to align with
  existing `git-*` maintenance target naming. Updated
  [DEV_GUIDE.md](DEV_GUIDE.md) target references accordingly.
- **Sync helper script rename.** Renamed `scripts/dev/sync-feature.py` to
  `scripts/dev/git-sync-feature.py` and updated Makefile usage accordingly.
- **README version visibility.** Added a current stable version line in
  [README.md](README.md) and wired it into `.bumpversion.cfg` so
  `make bump-version` updates it automatically.
- **Makefile usage/header completeness.** Expanded the Makefile `# Usage`
  header so it mirrors the user-facing target coverage in `make help`, with a
  pointer to `make help` for full argument-level usage details.
- **Sphinx warning cleanup (docs index/linking).** Updated docs link rewriting
  so `.github/SECURITY.md`/`.github/CONTACT.md` links resolve to copied docs
  assets (`SECURITY.md`/`CONTACT.md`), fixed archived handover toctree path in
  `docs/index.md`, removed duplicate `docs/index.rst` to avoid dual-index
  selection warnings, enabled MyST heading anchors in `docs/conf.py` to
  resolve in-document TOC links, and ensured `docs/_static/` exists.
- **README repository visibility.** Added explicit GitHub repository and issue
  tracker links near the top of [README.md](README.md) to improve discoverability
  in rendered contexts such as PyPI and Sphinx.
- **Enum-backed attribute IDs for stable docs ordering.** Refactored
  `EducationID`, `GenderID`, `HealthID`, `IncomeID`, `RegionID`,
  `EmploymentID`, and `WealthID` to use enum-backed declarations so canonical
  IDs are defined in-class (numeric/source order), retained compatibility for
  ad hoc integer IDs via `GABMAttributeID._missing_`, and enabled
  `autodoc_member_order = "bysource"` in `docs/conf.py` so
  generated docs preserve declaration order. Added contributor guidance in
  [DEV_GUIDE.md](DEV_GUIDE.md) for defining fixed numeric ID constants with
  enum-backed in-class declarations.

## [0.6.2] - 2026-11-15
- Fixed `python3 -m gabm --mode example` crash by supplying required
  `gender_id` when creating demo `Person` agents in `gabm.__main__.run_example`.


## [0.6.1] - 2026-11-15
- Fixed installed-runtime defaults for ONS-backed person naming by packaging
  `gabm.abm.data` CSV resources and resolving default ONS paths from package
  data first (with repository-layout fallback), preventing
  `python3 -m gabm` `FileNotFoundError` on missing
  `names_england_wales_ons_{male,female}.csv`.
- Added per-HPC defaults files at `scripts/hpc/aire/variables.sh` and
  `scripts/hpc/calder/variables.sh` with shared variable names
  (`VLLM_VERSION`, `VLLM_SIF`, `DEFAULT_WORKING_DIR`, `DEFAULT_CONDA_ENV`).
- Updated Aire/Calder HPC launch scripts to source per-system `variables.sh`
  files and use explicit version-pinned vLLM OpenAI SIF defaults rather than
  latest/unversioned image guidance.
- Clarified HPC operational docs with a script selection guide in
  `documentation/guides/hpc/Running_On_HPC_Systems.md`, including wrapper/entrypoint
  roles and guidance for adding variables files for new HPC systems.
- Updated reproducibility/release notes to align with version-specific vLLM SIF
  usage on Aire and Calder.
- Added `documentation/guides/Local_LLM_Setup_Guide.md` with an Ollama/local
  OpenAI-compatible workflow and added `OPENAI_BASE_URL` support in
  `gabm.io.llm.openai.OpenAIService` so local endpoints can be targeted without
  code edits.
- Split cross-platform runtime planning and benchmark guidance into
  `documentation/guides/experiments/Runtime_Planning_and_Benchmarking.md`,
  and kept `documentation/guides/Local_LLM_Setup_Guide.md` focused on local
  setup/execution steps.
- Updated `gabm.__main__` mode behavior so `auto` prefers `chat_opinion` when
  LLM credentials or `OPENAI_BASE_URL` are configured, and made `survey` a
  backward-compatible alias for `chat_opinion` instead of a placeholder error.


## [0.6.0] - 2026-11-15
- Added optional `execute_two_stage_question` and immutable
  `TwoStageSurveyResult` in `gabm.abm.survey`, with injected chat, exact prompt
  preservation, and an intermediate reasoning-recording callback. Existing
  survey APIs and transport behaviour are unchanged.
- Expanded generic network regression tests for feature similarity and missing
  values, diagnostics metrics, timeout handling and size caps, and exact seeded
  component bridges.
- Reorganized authored documentation under `documentation/` with topic-specific
  subdirectories (`handovers`, `reproducibility`, `release`, `hpc`,
  `planning`, `history`, `publication`) and updated cross-links/Sphinx
  navigation to match.
- Moved Calder chat concurrency launcher to
  `scripts/hpc/calder/chat/run_chat_concurrency.sh` and added
  `scripts/hpc/calder/chat_opinion/run_chat_opinion_concurrency.sh` wrapper for
  `chat_opinion` runs.
- Expanded roadmap 0.6 scope with release-target detail for calibrated
  `chat_opinion` workflows and associated evidence expectations.
- Fixed Calder concurrent launcher worker throttling so client concurrency counts
  only simulation workers (not background server/monitor processes), preventing
  fixed-seed runs from stalling after the first worker.
- Added Aire concurrent chat launchers at
  `scripts/hpc/aire/chat/run_chat_concurrency.sh` and
  `scripts/hpc/aire/chat_opinion/run_chat_opinion_concurrency.sh`, including
  node-local scratch stage-in/out for run data.
- Added canonical generic HPC concurrency entrypoints
  (`scripts/hpc/calder/run_concurrency.sh`,
  `scripts/hpc/aire/run_concurrency.sh`) while retaining existing `chat/` and
  `chat_opinion/` launcher paths as compatibility wrappers.
- Consolidated Calder/Aire one-time HPC setup guidance into
  `documentation/guides/hpc/Running_On_HPC_Systems.md` and removed the redundant
  `RunningApertusOnCalder.md` docs.
- Added `scripts/hpc/aire/run_concurrency_flash.sh` to stage heavy Aire assets
  (SIF/model) to `/flash` for NVMe-local execution and sync outputs back to
  persistent scratch before job completion.
- Fixed Aire flash launcher base-path defaults to avoid unwritable
  `/flash/$USER` assumptions by preferring writable job flash paths
  (e.g. `$TMP_SHARED`/`/mnt/flash/tmp/job.<JOB-ID>`) and emitting clearer
  configuration guidance when no writable flash path is available.
- Added per-job flash timing metrics in the Aire flash launcher
  (`flash_stage_timing.log`) capturing stage-in model/SIF durations, core run
  duration, stage-out duration, and total elapsed time for performance
  comparisons against non-flash runs.


## [0.5.0] - 2026-11-09
- Version bump release (`0.4.1` → `0.5.0`) with no additional functional
  changes recorded in the changelog.


## [0.4.1] - 2026-11-09
- Version bump release (`0.4.0` → `0.4.1`) with no additional functional
  changes recorded in the changelog.


## [0.4.0] - 2026-11-09
- Added generic seeded network builders, structural diagnostics, and
  connectivity repair in `gabm.abm.networks`. Declared their runtime
  dependencies and documented the API; downstream CAG wiring remains pending
  publication of a new GABM release.


## [0.3.0] - 2026-10-23
- Added layered trait state in `Person`:
  - immutable canonical `initial_trait_values` (Big Five defaults);
  - mutable `base_traits` for simulation evolution;
  - typed `TraitBeliefState` for self, other, and higher-order trait beliefs.
- Added `export_trait_state()` and `import_trait_state()` for reproducible trait-state checkpointing.
- Added `reflect_on_traits()` to update mutable base traits toward self-trait opinions.
- Extended tests for reproducible trait generation, trait immutability/mutability layers, trait belief hierarchy, reflection behavior, and state roundtrips.
- Updated `README.md` and `USER_GUIDE.md` with trait-state modeling guidance.
- Added/expanded chat example operation:
  - standardized chat command (`run-example-chat`) and metadata-rich output artifacts;
  - OpenAI request seed (`llm_seed`) handling and `system_fingerprint` capture;
  - cache bypass mode (`--no-cache`) to force live prompting.
- Added richer `chat_opinion` example with opinion trajectories and plot artifacts.
- Added ensemble workflows for `chat` and `chat_opinion` examples:
  - per-example `ensembles` source/test/output structure;
  - seed-window sweep runners with CSV/JSON/plot outputs;
  - aggregate sweep comparison utility for hosted-vs-HPC analysis.
- Added awkward-conversation controls and dissimilar-pair selection options for stress-testing interaction dynamics in `chat` and `chat_opinion`.
- Improved temporal realism APIs:
  - `Person` support for exact DOB, year-of-birth, exact age, and age ranges;
  - sub-year environment date stepping and birthday-event helpers.
- Updated application entry behavior in `__main__.py` with `auto` mode defaulting to chat when LLM credentials are configured.
- Reorganized HPC operational scripts under `scripts/hpc/` with compatibility wrapper retained at repository root for existing workflows.


## [0.2.6] - 2026-02-20
- [Public release on PyPI](https://pypi.org/project/gabm/0.2.6/)
- Major ABM improvements.


## [0.2.5] - 2026-02-19
- [Public release on PyPI](https://pypi.org/project/gabm/0.2.5/)
- Major ABM improvements.


## [0.2.2] - 2026-02-18
- [Public release on PyPI](https://pypi.org/project/gabm/0.2.2/)
- ABM running and outputs graphs showing change of opinion over time.
- Random seed set for reproducibility.
- Updated USER_GUIDE.md.
- Migrated LLM integration from deprecated `google-generativeai` to the new `google-genai` AP.
- Extended and improved the test suite to cover all LLM service classes.


## [0.2.0] - 2026-02-17
- [Public release on PyPI](https://pypi.org/project/gabm/0.2.0/)
- Implemented class architecture for LLM services.
- Added `publicai` LLM service.
- LLM models from Hugging Face that can optionally be used locally.
- New scripts to compile [PyPI specific README](https://github.com/compolis/GABM/blob/main/README-pypi.md).


## [0.1.1] - 2026-02-11
- [Public release on PyPI](https://pypi.org/project/gabm/0.1.1/)
- Builds are platform agnostic.
- Makefile `pypi-release` and `testpypi-release` targets added for uploading to [PyPI](https://pypi.org/) and [TestPyPI](https://test.pypi.org/).
- All scripts use [Python logging](https://docs.python.org/3/library/logging.html) to write logs in `data/logs` with rotating file handlers for each script.
- [Sphinx documentation released on GitHub Pages](https://compolis.github.io/GABM/).


## [0.1.0] - 2026-02-06
- Documentation added:
  - [README](README.md)
  - [Road Map](documentation/planning/ROADMAP.md)
  - [User Guide](USER_GUIDE.md)
  - [Developer Guide](DEV_GUIDE.md)
- LLM setup tested and working.
- Persistent caching implemented.