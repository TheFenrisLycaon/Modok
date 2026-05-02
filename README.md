# Modok

[![GitHub Actions Build Status](https://github.com/TheFenrisLycaon/MODOK-Tools/actions/workflows/build.yml/badge.svg)](https://github.com/TheFenrisLycaon/MODOK-Tools/actions/)
[![GitHub Actions Build Status](https://github.com/TheFenrisLycaon/MODOK-Tools/actions/workflows/mkdocs.yml/badge.svg)](https://github.com/TheFenrisLycaon/MODOK-Tools/actions/)

A comprehensive toolset designed for rapid note creation using the Obsidian Vault.

---

## Overview

Modok is a robust suite of utilities designed to streamline the process of creating, organizing, and managing notes via the Obsidian Vault. Built with Python 3.14 and Google Fire, this project allows you to quickly interact with your knowledge base via the command line.

---

## Prerequisites

Before installation, ensure you have:

- **Python 3.14+** installed.
- **uv** (the fast Python package installer and resolver) installed on your system.
- **Git** installed on your system.

---

## Installation

To install the dependencies and setup the project using `uv`:

```bash
uv sync
```

---

## Usage

The toolset offers a command-line interface (CLI) built on top of Google Fire to interact with the Obsidian Vault.

You can run the CLI via `uv`:

```bash
uv run modok
```

### Examples

```bash
# Setup the configuration
uv run h config setup

# Quick capture a note
uv run modok quick-capture --name "My Idea" --content "A brilliant new idea"

# Capture a thought
uv run modok capture thought --name "Reflections" --summary "Daily thoughts" --content "Today was productive."
```

Alternatively, you can call the main script directly:

```python
from modok import cli
cli.main()
```

---

## Development

To run the full suite of tests locally, we use `pytest` managed via `uv`:

```bash
uv run pytest
```

To format and lint code using Ruff and Mypy:

```bash
uv run pre-commit run --all-files
```

---

## License

This project is licensed under the [Apache Software License 2.0](LICENSE).
