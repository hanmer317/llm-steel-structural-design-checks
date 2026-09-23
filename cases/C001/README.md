# C001 — Beam with end restraint to bottom flange only

Source as documented: **SCI P360, Worked Example 1, printed pp. 85–87 / PDF pp. 101–103**. The original SCI PDF was not rechecked during packaging.

## Files

| Material | Read | Machine-readable |
|---|---|---|
| Case documentation | [Markdown](documentation/documentation.md) | [JSON](documentation/documentation.json) |
| Generation task v7 | [Markdown](tasks/generation/task.md) | [JSON](tasks/generation/task.json) · [Exact exported task text](tasks/generation/prompt.txt) |
| Logic task v7 | [Markdown](tasks/logic/task.md) | [JSON](tasks/logic/task.json) · [Exact exported task text](tasks/logic/prompt.txt) |
| Generation response | [Markdown](runs/gpt6_generation_001/response.md) | [JSON](runs/gpt6_generation_001/response.json) |
| Logic response | [Markdown](runs/gpt6_logic_001/response.md) | [JSON](runs/gpt6_logic_001/response.json) |
| Items to be assessed | [Original workbook](../../originals/item-to-be-assessed/C001_Assessment_List_Confirmed%281%29.xlsx) | [36 final items](item-to-be-assessed/items.json) · [Construction history](item-to-be-assessed/construction.json) |
| Generation comparison | [Original workbook, C001 rows](../../originals/comparison_results/GPT%206%20comparison.xlsx) | [35 records](comparison_results/gpt6_generation_001/comparison_v1.json) |
| Logic comparison | [Original workbook, C001 rows](../../originals/comparison_results/GPT%206%20comparison.xlsx) | [1 record](comparison_results/gpt6_logic_001/comparison_v1.json) |

[File and ID map](manifest.json) · [Dimension definitions](../../criteria/v1/dimensions.md) · [Engineering impact definitions](../../criteria/v1/engineering_impact.md)

## Association rules

Generation and Logic are separate tasks. The source item workbook assigns `C001-G-001` through `C001-G-035` to Generation and `C001-L-001` to Logic. This is not 36 scores for each response. No extra scores are inferred.

Each comparison file points to its corresponding `run_id` / `response_id`; each row points to `item_id`. Associations follow the owner-supplied file labels and source Assessment Level, not a recovered raw model-request log. Current criteria `v1` is a supplied-file snapshot; the exact historical scoring version is unverified.

The final item workbook's Gold and the comparison workbook's Gold are different source wordings. Both are retained in their own records without overwriting or reconciling them. Source labels, including `MIssing Information`, literal `N.A.`, empty cells, and existing judgments are preserved.

## What is retained

The documentation retains its original sections, 35 native mathematical objects, 7 table data rows, and embedded figure under [documentation/assets/](documentation/assets/). Only the trailing editorial audit note is omitted from processed documentation.

The Generation response includes C001 plus its required shared context (7 C001 mathematical objects + 5 shared). The Logic response includes 43 C001 mathematical objects. Both retain source-access disclosures. All mathematical object counts exclude formula-like text entered as ordinary prose.

`provenance.json` files point into archived Word XML. They are traceability aids, not source verification or engineering approval. Original Word and Excel files are archived (response copies omit embedded fonts only) under [originals/](../../originals/).
