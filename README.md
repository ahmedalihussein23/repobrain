# RepoBrain

RepoBrain is a small, local-first Python repository indexer. It extracts class and function definitions, imports, and source locations with the standard-library AST parser, without importing or executing project modules.

## Problem

When starting in an unfamiliar Python codebase, developers often need a quick map of symbols and imports before opening files manually. RepoBrain creates a searchable JSON index while keeping the scan deterministic and offline.

## Features

- Indexes `.py` files and records classes, functions, async functions, imports, and line numbers.
- Skips common virtual environments, Git metadata, caches, and installed package directories.
- Records syntax errors per file and continues scanning.
- Uses Python's standard library; no model, database, or network service is required.
- Writes relative paths so generated indexes do not expose the absolute path of the scanned workspace.

## Install

Requires Python 3.11 or later.

```bash
git clone https://github.com/ahmedalihussein23/repobrain.git
cd repobrain
python -m pip install .
```

## Quick start

```bash
repobrain index ./your-python-project --output repo-index.json
repobrain search repo-index.json Engine
```

`index` only reads Python source. Review the generated index before sharing it, since symbol names and imports can reveal project structure.

## Compatibility and comparison

| Tool | Primary approach | RepoBrain's scope |
|---|---|---|
| RepoMix | Packages repository content into model-ready context | RepoBrain emits a compact symbol/import JSON index and does not prepare prompts or bundle source text |
| Graphify | Builds a knowledge graph from code and documents | RepoBrain provides a dependency-free, Python-only symbol inventory; it does not claim semantic relations or graph search |

These are scope distinctions, not a benchmark or claim that RepoBrain is better. No matched performance or retrieval-quality comparison has been run.

## Validate

```bash
python -m unittest discover -s tests -v
```

The tests use temporary Python fixtures and do not contact external services.

## Limitations

- Python source files only; other languages are not indexed.
- Search matches symbol names lexically and case-insensitively.
- The index is not a complete dependency graph and does not resolve dynamic imports.
- Large repositories can produce large JSON files; no incremental index is implemented.
- No live comparison benchmark against other repository analysis tools has been performed.

## Privacy and security

Scanning is local and offline. Do not index repositories you are not authorized to inspect. Review generated JSON before sharing it. See [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).
