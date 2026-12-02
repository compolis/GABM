---
title: "GABM: Generative Agent Based Modelling Framework"
authors:
  - name: Ajaykumar Manivannan
    affiliation: 1
  - name: Charlie Pilgrim
    affiliation: 1
  - name: Viktoria Spaiser
    affiliation: 1
  - name: Andy Turner
    affiliation: 1
affiliations:
  - name: University of Leeds
    index: 1
---


# Introduction

GABM is a flexible, extensible [Python](https://www.python.org/) framework for developing agent-based models that use Large Language Model (LLM) services and programs for reasoning. It implements persistent response caching and is designed to reproduce results where possible.

GABM is available via [The Compolis GABM GitHub Repository](https://github.com/compolis/GABM) which is managed within the [University of Leeds GitHub Enterprise](https://github.com/enterprises/the-university-of-leeds). GABM is also released and made available via [PyPI](https://pypi.org/) as [https://pypi.org/project/gabm/](https://pypi.org/project/gabm/).

This work was funded as part of a Future Leaders Fellowship Grant awarded to Viktoria. Initial exploratory work was undertaken by Ajay and Charlie. GABM formed as an attempt to abstract the general functionality required for agent based modelling using LLMs for agent reasoning.


## Software Licensing

GABM is released under the 3-clause BSD license, which clearly defines user rights, redistribution, and liability limitations. This permissive license encourages broad adoption and collaboration while protecting developers.


## Documentation

The main entry point is the [GABM GitHub Repository README](https://github.com/compolis/GABM?tab=readme-ov-file) or the [Sphinx documentation site served via GitHub Pages from the repository](https://compolis.github.io/GABM).

Python source code contains Docstrings and inline comments to provide essential context for developers and maintainers. Comments in scripts, configuration, and data files clarify intent and usage.

The Sphinx documentation and the PyPI README are automatically generated using [GNU make](https://www.gnu.org/software/make/).

There are guides for users and developers that refer to other documentation for running models in different ways.


## Automation

To make development and deployment easier, [GNU make](https://www.gnu.org/software/make/) and specific Makefile targets along with associate Python scripts are used to automate workflows in a platform agnostic manner. [GitHub Actions](https://github.com/features/actions) are also used for checking and testing [GitHub Pull Requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests).

For example, a `docs` Makefile target calls a `docs.py` script to preprocess Markdown files from the repository root into the `docs` directory, then builds the Sphinx documentation. This approach ensures consistency, reduces manual effort, and helps keep things up to date.

Makefile targets are chained as necessary to make the release process straightforward.

GABM scripts for development are named to match their corresponding Makefile targets.


## Build Requirements and Dependency Management

GABM is currently based on Python >=3.12. There are different dependency requirements for users and developers.

For reproducibile builds, requirements.txt and requirements-dev.txt clearly specify dependencies: user requirements are pinned, while developer dependencies offer more flexible to try different dependency versions.

For users wanting to locally use LLMs and download these from [Hugging Face](https://huggingface.co/), a separate requirements-local-llm.txt is provided.


## Logs, Caches, and Data Management

Logs are captured during model run executions to along with caches that store prompts and responses from LLMs. Logs and caches can grow large and are not stored in the GitHub repository. 


# Statement of Need

TODO: Why build something new and not use existing software?

## [Concordia](https://github.com/google-deepmind/concordia)

Concordia is introduced in Vezhnevets et al. (2023) [@vezhnevets2023concordia] as a library for generative agent-based modelling that leverages LLMs to enable agents to act, reason, and interact in simulated physical, social, or digital environments. A Game Master agent mediates between agent intentions and environment constraints. Vezhnevets et al. (2023) [@vezhnevets2023concordia]  demonstrates the potential of LLM-driven ABMs to simulate complex, language-mediated behaviors and interactions.

## [Mesa-LLM](https://github.com/mesa/mesa-llm)

Mesa-LLM integrates large language models (LLMs) as decision-making agents into the Mesa agent-based modeling (ABM) framework. It enables sophisticated, language-driven agent behaviors, allowing researchers to model scenarios involving communication, negotiation, and decision-making influenced by natural language.


# Acknowledgements

- We gratefully acknowledge support from the [University of Leeds](https://www.leeds.ac.uk/). Funding for this project comes from a UKRI Future Leaders Fellowship awarded to [Professor Viktoria Spaiser](https://essl.leeds.ac.uk/politics/staff/102/professor-viktoria-spaiser) (grant reference: [UKRI2043](https://gtr.ukri.org/projects?ref=UKRI2043)).
- GABM was developed with assistance from [GitHub Copilot](https://github.com/features/copilot) to help generate, refactor, document and test code.


# AI Usage Disclosure
This project used GitHub Copilot to help generate, refactor, document and test code. It was also used to draft and edit this paper.


# References
See paper.bib for references.
