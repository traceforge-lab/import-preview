# ImportPreview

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

## Example impact

The documented six-row fixture contains three blocked rows. The chart compares a hypothetical unchecked import that attempts every row with the preview's reported blocked rows being withheld by the operator. It is a scenario, not a timed benchmark; the plugin does not perform or enforce the import.

```text
Risky rows submitted (lower is better)
Without review   ███  3
With preview          0
```

A careful manual review can also reach zero. No speed or accuracy advantage over manual review has been measured.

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

Open an issue with a minimal, synthetic example if you encounter a format or rule the tool should handle. For a pull request, include a regression test and run `python -m unittest discover -s tests -v`. Use `claude plugin validate .` to verify the marketplace metadata.

MIT licensed.
