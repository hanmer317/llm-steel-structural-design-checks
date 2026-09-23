# LLM Performance on Steel Structural Design Checks

A source-traceable collection of steel design cases, task prompts, model responses, assessment items, and comparison results.

**Current scope: C001 only.** Two task modes, two archived responses, 36 items to be assessed, and 36 comparison records (35 Generation + 1 Logic). No model was run or re-rated when assembling this repository.

## Start here

- [C001: documents, tasks, responses and results](cases/C001/README.md)
- [Dimension definitions](criteria/v1/dimensions.md) · [Engineering impact definitions](criteria/v1/engineering_impact.md)
- [File formats and update rules](FORMATS.md)
- [Source archive and checksums](originals/inventory.json)
- [Validation report](validation_report.json)

```text
criteria/                         Shared definitions, supplied snapshot v1
cases/C001/
  documentation/                  JSON + Markdown + assets/
  tasks/generation/ and logic/    JSON + Markdown + model-facing prompt.txt
  item-to-be-assessed/             Final items + construction history
  runs/                           Model responses and capture metadata
  comparison_results/             Separate, versioned comparison records
originals/                        Source Word and Excel archives
schemas/                          Format checks
scripts/                          Export, source comparison, validation, publishing
```

## Use

Read the linked Markdown files. To run the current C001 task, use the corresponding `tasks/.../prompt.txt` as the model-facing text. Do not send the complete case record, reference solution, items, or comparison results to the answering model. `0. Role` remains part of the task text; no API system-message wrapper is assumed.

Save any new response under a new run directory; keep its comparison records separately under `comparison_results/`. Record the exact input, service model identifier, settings and timestamp when available. Do not overwrite archived answers or grades.

```bash
python -m pip install -r requirements.txt
python scripts/validate.py
```

Markdown and task text are generated from JSON. Item/comparison JSON and criteria Markdown are exported from the supplied Excel cells. No independent manual editing of derived views is needed.

## Source and execution boundaries

The source reports contain C001–C020 and are archived once; only C001 is extracted as case data. Shared report context and C001-cited references are kept separately within each response. Examples of other cases in shared criteria are retained as source text, not added as case records.

The responses disclose previous source exposure and are **not claimed to be blind runs**. Exact API model identifiers, original generation settings and timestamps were not supplied. The Logic report's recorded prompt checksum differs from the current uploaded file; a byte-identical historical input is not asserted. The supplied comparison rows are preserved, not re-scored or certified against new criteria.

The processed Documentation omits its trailing editorial audit note at the owner's request. The source Word is unchanged. Content conversion does not certify engineering correctness.

**Start as a private repository.** Public redistribution and licensing of SCI-derived text, figures and uploaded sources have not been established. See [RIGHTS.md](RIGHTS.md).

[Publishing instructions](PUBLISH.md)
