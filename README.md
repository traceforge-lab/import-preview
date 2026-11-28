<!-- traceforge:header:start -->
<p align="center"><img src=".github/assets/banner.svg" alt="ImportPreview: Previews inserts, updates, duplicate keys and ambiguous dates before you import a CSV." width="100%"></p>

<p align="center">
  <a href="https://github.com/traceforge-lab/import-preview/actions/workflows/ci.yml"><img src="https://github.com/traceforge-lab/import-preview/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT"></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  <a href="#install"><img src="https://img.shields.io/badge/Claude%20Code-plugin-D97757?logo=claude&logoColor=white" alt="Claude Code plugin"></a>
</p>

<p align="center"><a href="#install">Install</a> · <a href="#example">Example</a> · <a href="#support">Support</a></p>
<!-- traceforge:header:end -->

Preview inserts, updates, duplicate keys, and ambiguous dates before importing a CSV. Run it in Claude Code or directly from the terminal. The tool reads local files and writes a JSON report to stdout.


## At a glance

| Input | Output | Best for |
|---|---|---|
| Baseline and incoming CSV | JSON change preview | Reviewing imports before writing data |

```mermaid
flowchart LR
 A[Baseline CSV] --> C[Compare keys and values]
 B[Incoming CSV] --> C
 C --> D[Review changes and blocked rows]
 D --> E[Separate import decision]
```

## Results on the example

![Bar chart from the bundled example: 1 new row, 1 changed row (price 12.00 → 12.50), 1 unchanged row and 3 blocked rows: 1 ambiguous date and 2 duplicate keys](docs/preview.svg)

Of the six incoming rows, one is new, one changes a price, one is unchanged, and three are blocked: one has a date that reads as either month/day or day/month, and two share the same key. ImportPreview only reports this; deciding what to import, and doing it, stays with you.

## Install

Use Python 3.10 or newer. Install the commands into a virtual environment and keep that environment active when starting Claude Code. You can also use `pipx install .` for a persistent command on your PATH.

```sh
git clone https://github.com/traceforge-lab/import-preview.git
cd import-preview
python -m pip install .
```

In Claude Code, add the GitHub marketplace and install the plugin.

```text
/plugin marketplace add traceforge-lab/import-preview
/plugin install import-preview@traceforge-import-preview
/reload-plugins
```

For a local checkout or extracted archive, install the Python package from its root and use `/plugin marketplace add ./` from the same directory.

Then run `/import-preview:compare` and provide the local file paths.

## Example

```sh
import-preview examples/baseline.csv examples/incoming.csv --key sku --date-column received
```

The example reports one new row, one update, one unchanged row, and three blocked rows. One has an ambiguous date and two share a key. Line numbers refer to the first physical line of each record, including records with quoted newlines. Both files must be UTF-8, optionally with a BOM. Use `--delimiter ";"` for semicolon-delimited files and repeat `--date-column` for each field to check.

Keys and values are compared as exact text. For example, `12.00` and `12,00` are reported as a change. Incoming columns can be a subset of the baseline fields. A row absent from the incoming file is left out of the preview. The report includes raw source values and should be kept local when those values are sensitive.

The command returns 0 for a clean result, 1 for findings, and 2 for input or configuration errors. Redirect stdout to keep a JSON report.

## Contribute

`python docs/make_charts.py` reruns the example and rebuilds the figure in `docs/`. Open an issue with a minimal, synthetic example if you encounter a format or rule the tool should handle. For a pull request, include a regression test and run `python -m unittest discover -s tests -v`. Use `claude plugin validate .` to verify the marketplace metadata.

<!-- traceforge:footer:start -->

## Project layout

| Path | Contents |
| --- | --- |
| [`.claude-plugin/`](.claude-plugin) | Claude Code marketplace manifest |
| [`.github/`](.github) | CI workflows, issue and pull request templates |
| [`docs/`](docs) | Guides, README figures and the script that rebuilds them |
| [`examples/`](examples) | Runnable examples and fixtures used in this README |
| [`plugins/import-preview/`](plugins/import-preview) | Claude Code plugin: manifest, skills, and its README |
| [`src/`](src) | Library and command-line source |
| [`tests/`](tests) | Test suite |
| [`pyproject.toml`](pyproject.toml) | Python package metadata |

## Support

Questions, bugs and ideas are welcome in English or Portuguese.

- 🐞 [Report a bug or request a feature](https://github.com/traceforge-lab/import-preview/issues/new/choose)
- 🤝 [Contributing guide](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md)
- 🔒 [Security policy](SECURITY.md). Report vulnerabilities privately; never in a public issue.

## More from TraceForge Lab

| Project | What it does |
| --- | --- |
| [**SheetContract**](https://github.com/traceforge-lab/sheet-contract) | Checks XLSX data against a versioned contract and reports every failure with its cell address. |
| [**UpgradeReplay**](https://github.com/traceforge-lab/upgrade-replay) | Replays an upgrade on data created by the previous version and compares the business results. |
| [**ProofGate**](https://github.com/traceforge-lab/proof-gate) | Stops Claude Code from claiming tests pass or a bug is fixed unless a check ran after the last edit and succeeded. |
| [**VerifyStamp**](https://github.com/traceforge-lab/verify-stamp) | Shows which verification results still apply to the code in your Git worktree, and marks the rest stale. |
| [**SourceLedger**](https://github.com/traceforge-lab/source-ledger) | Keeps each claim tied to its source file, page and excerpt, and lists the claims to review when a source changes. |

→ [All TraceForge Lab projects](https://github.com/traceforge-lab)

## License

Released under the [MIT](LICENSE) license.

---

<p align="center"><sub>Maintained by <a href="https://github.com/traceforge-lab">TraceForge Lab</a> · ImportPreview</sub></p>
<!-- traceforge:footer:end -->
