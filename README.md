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
  <a href="https://pypi.org/project/gabm/" title="PyPI">
    <img src="https://img.shields.io/pypi/v/gabm" alt="PyPI" />
  </a>
</p>

# GABM: Generative Agent-Based Model

Current stable version: **0.7.1** (see [CHANGE_LOG.md](CHANGE_LOG.md)).
GitHub repository: <https://github.com/compolis/GABM/>
PyPI package: <https://pypi.org/project/gabm/>
Issue tracker: <https://github.com/compolis/GABM/issues>


## Table of Contents
- [Overview](#overview)
- [License](#license)
- [Code of Conduct and Reporting](#code-of-conduct-and-reporting)
- [Roadmap](#roadmap)
- [Change Log](#change-log)
- [Development History](#development-history)
- [User Guide](#user-guide)
- [Developer Guide](#developer-guide)
- [Acknowledgements](#acknowledgements)


## Overview
[GABM](https://github.com/compolis/GABM/) is a flexible, extensible [Python](https://www.python.org/) framework for developing agent-based models that use Large Language Model (LLM) services and programs for reasoning. It implements persistent response caching and is designed to reproduce results where possible.

Recent agent-state additions include layered trait modeling support:
- Immutable canonical initial trait values per agent (including the Big Five defaults).
- Mutable base traits that can evolve during simulation.
- Structured trait belief state for self and higher-order beliefs about other agents.
- Trait-state export/import helpers for reproducible checkpoints and replay.
- Person-level name state with explicit assignment support and ONS-backed auto-assignment when no name is provided.


## License
See [LICENSE](LICENSE).


## Code of Conduct and Reporting
Please see our [Code of Conduct](CODE_OF_CONDUCT.md) for guidelines on expected behavior and reporting issues.

For security or conduct concerns, you can also use the `Contact maintainers` link on the GitHub repository, or see the [.github/SECURITY.md](.github/SECURITY.md) file in the documentation for details on confidential reporting.


## User Guide
Please use the [User Guide](USER_GUIDE.md).


## Developer Guide
Please use the [Developer Guide](DEV_GUIDE.md).

Quick command reminders for contributors:
- `make test` for the default offline-safe test run.
- `make llm-drift-check` for periodic cache-cleared live LLM drift checks (run in a network-connected environment).


## Roadmap
See [ROADMAP.md](documentation/planning/ROADMAP.md) for planned next steps and future goals.


## Change Log
See [CHANGE_LOG.md](CHANGE_LOG.md) for details of each release.


## Development History
The collaborative development of GABM is captured in the [DEVELOPMENT_HISTORY.md](documentation/history/DEVELOPMENT_HISTORY.md).


## Acknowledgements
This project was developed with significant assistance from [GitHub Copilot](https://github.com/features/copilot) for code generation, refactoring, and documentation improvements.

We gratefully acknowledge support from the [University of Leeds](https://www.leeds.ac.uk/). Funding for this project comes from a UKRI Future Leaders Fellowship awarded to [Professor Viktoria Spaiser](https://essl.leeds.ac.uk/politics/staff/102/professor-viktoria-spaiser) (grant reference: [UKRI2043](https://gtr.ukri.org/projects?ref=UKRI2043)).