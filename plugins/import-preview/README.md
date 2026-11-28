# ImportPreview

Compare an incoming CSV against a destination snapshot before importing. The report shows changed fields, new rows, blocked rows, and exact line numbers for ambiguous dates or duplicate keys. Install the Python command from the repository with `python -m pip install .`. Run `/import-preview:compare` to provide the two CSV files and the key column.

Install the plugin in Claude Code.

```text
/plugin marketplace add traceforge-lab/import-preview
/plugin install import-preview@traceforge-import-preview
```
