# Formats and maintenance

## One role for each representation

| Artifact | Structured record | Reading view | Original source |
|---|---|---|---|
| Documentation | `documentation.json` | `documentation.md` | DOCX |
| Generation / Logic task | `task.json` | `task.md`; `prompt.txt` for model input | DOCX |
| Model response | `response.json` | `response.md` | DOCX report |
| Item to be assessed | `items.json` | Original workbook | XLSX |
| Comparison results | `comparison_v1.json` | Original workbook | XLSX |
| Shared criteria | No separate full-text JSON required | Complete Markdown | XLSX |

The document, task and response schemas remain distinct because their roles differ. They share ordered sections and typed text, equation and table elements. Simple documentation tables use `columns + rows`; mathematical cells retain LaTeX. Images are separate files referred to by relative paths. Arrays specify reading order; IDs identify records rather than positions.

Item/comparison exports are arrays of row records. `field_map` maps JSON keys to the **exact** workbook column headings. `_source_row` identifies the original Excel row. Literal strings such as `N.A.` are not converted to null; blank cells remain null. No grades or engineering impacts are recomputed. Construction history retains all 17 semantic chunks and 36 raw items; `items.json` contains the 36 final items only.

Criteria Markdown contains every nonempty cell of all five dimension sheets and both engineering-impact sheets, including examples and final decision rules. Source-cell comments allow tracing it back to Excel. It is not a summary. Snapshot `v1` is a packaging label, not a verified date/version of historical scoring rules.

## Update in one direction

1. **Documentation / tasks:** review the source; update the validated JSON; regenerate the reading/model-input views. Do not rewrite the task in the renderer.
2. **Responses:** archive the received output; make a faithful structured extraction. Correct only extraction errors, not model content. New answers get new run IDs.
3. **Items / comparisons:** review the Excel source; export its rows. New evaluations receive new comparison versions; do not overwrite historical scores.
4. **Criteria:** for this initial import, regenerate the complete Markdown from Excel. Once Markdown becomes the editing master, explicitly change this policy and snapshot version; do not edit both sources independently.

```bash
python scripts/export_views.py --check
python scripts/export_evaluation.py --check
python scripts/validate.py
```

To intentionally regenerate stale exports, run the first two commands without `--check`. Back up edits first. `export_evaluation.py` is configured for the supplied C001 files; it is a transparent prototype, not a universal spreadsheet converter. It fails on unsupported formula cells in record data rather than inventing results. The shared schemas and document-view traversal can be reused for later cases after source-specific extraction is checked.

## Reproduction boundaries

Only `prompt.txt` is intended for the answering model. JSON metadata, gold/reference solution, item records and old comparisons stay on the storage/evaluation side. Re-running the supplied task does not guarantee the same answer from a changing or stochastic model. No live model call or automatic engineering grader is included.

The archived response label `GPT 6` is owner-supplied. Exact API model identifiers and original settings are unknown. The Logic source report records a different prompt checksum from the current uploaded v7 DOCX; the difference is preserved, not silently resolved. Keep the original report notes, even though the separate documentation audit note has been omitted as requested.

## Paths and versions

Paths inside each artifact are relative to that artifact's directory. Paths in `cases/C001/manifest.json` and `originals/inventory.json` are relative to the repository root. Source originals are not copied into each derived-file folder.

Schema versions describe serialization rules; prompt `v7` describes supplied task labels; comparison `v1` and criteria snapshot `v1` describe these imports. A future schema migration, task revision, new answer, or re-rating is a distinct change.

## Archive copies

The two response reports contained embedded font binaries. These fonts and their package registrations are omitted from archive copies; all non-font content parts, including `word/document.xml`, are byte-identical to the uploads. Original-source SHA-256 in `response.json` describes the upload; archived-copy SHA-256 is in `originals/inventory.json`. No word, equation, table or rating is changed by font removal. Other source files remain byte-identical.

## Source-fidelity checks

The validator checks JSON schemas, duplicate keys, original-file hashes, Word-to-task paragraph equality, native math archive counts, documentation figure bytes, item-ID links, all C001 exported spreadsheet values and full criteria exports, generated view consistency, relative file paths and manifest links. It does **not** certify engineering correctness, source publication accuracy, or the semantic correctness of historical marking.
