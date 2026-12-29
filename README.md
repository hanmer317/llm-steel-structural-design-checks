# Performance of Large Language Models in Structural Steel Design Checks

**Hanmo Wang, Zheyuan Zhang and Xin Meng**  
Department of Civil and Environmental Engineering, National University of Singapore

A large language model (LLM) may calculate a resistance correctly but use the wrong design rule or omit a required check. This study examines how often these errors occur and whether they invalidate the design verification.

The main study asks whether LLMs can check **109 specified steel designs** against the first-generation Eurocodes with the UK National Annexes. A separate study asks whether they can select the **lightest feasible steel section** in **500 cases**.

## Repository folders

| Folder | Contents |
| --- | --- |
| [cases](cases/) | 109 case descriptions, sources and classifications |
| [judgement_library](judgement_library/) | Assessment principles, templates and the current judgement library |
| [tasks_and_responses](tasks_and_responses/) | Available original Word files and text exports of prompts and responses |
| [comparison_records](comparison_records/) | Current scores, archived evidence and readable example comparisons |
| [design_selection](design_selection/) | 500 cases and 1,500 reference-versus-model selection records |

## Guide to the research materials

| Material | What you can find |
| --- | --- |
| [Case documentation](#case-documentation) | The source, design conditions and classification of each of the 109 cases |
| [Judgement library](#judgement-library) | Examples showing how the assessment rules were applied |
| [Task prompts and model responses](#task-prompts-and-model-responses) | What each model was asked to do and how it responded at each assessment level |
| [Comparison records](#comparison-records) | The reference answer, response evidence, score and engineering impact for each evaluation item |
| [Design selection](#design-selection) | The reference section and the sections selected by three models for each of the 500 cases |

**Start with [Case C019](cases/C019/case_information.md).** The [worked example](#worked-example-c019) shows why a model can obtain the expected resistance and still miss a required check.

## Case documentation

The [case register](cases/Case_register_109.md) lists **89 published worked examples** and **20 newly constructed cases**. Most published examples came from design guides issued by the Steel Construction Institute (SCI). Claude assisted in drafting the new problem statements. The reference solutions for the new cases were calculated using Tekla Tedds.

| Design scenario | Cases | Examples |
| --- | ---: | --- |
| Members | 56 | Beams, columns and beam-columns |
| Connections | 45 | Beam-to-column, beam-to-beam and column-to-column connections |
| Other design problems | 8 | Plated structures and fire design |
| **Total** | **109** | |

Each case specified the design, loads and restraints. Information from drawings was presented in words. If the original example included a design choice, the selected section or connection detail was supplied as a fixed input.

Browse the [case folders](cases/) or filter the [CSV register](cases/Case_register_109.csv) by source, design type, material, limit state, temperature, standard or number of required checks. For original figures, consult the [source publications](cases/Source_publications.csv) at the pages listed for each case. The [metadata notes](cases/Metadata_review_notes.csv) flag uncertain classifications. Case numbers are not consecutive. `CO1` and `C001` are different cases.

To explore possible training-data contamination, the study also compared the 20 new cases with 58 published examples covering the same six design types. The register marks these examples with `in_matched_published_subset = Y`. Matching by type cannot rule out differences in difficulty or establish prior exposure.

## Task prompts and model responses

Seven model versions were assessed on the 109 cases. The table uses the names reported in the manuscript.

| Model family | Versions | Access method |
| --- | --- | --- |
| GPT | GPT-4o, GPT-5 | OpenAI API |
| GPT | GPT-6.1 Sol Ultra | OpenAI Codex |
| Claude | Claude Opus 3, Claude Opus 4.5, Claude Opus 5.5 | Claude |
| Gemini | Gemini 3.8 Flash | Google AI Studio |

Each model received two prompts per case in separate sessions or API requests, with one response per prompt. Both prompts used the same problem definition. **The models were not shown the reference solution.**

| Assessment level | What the prompt supplied | What was assessed |
| --- | --- | --- |
| Generation (`G`) | The required checks and their order | How the model carried out the specified checks (D1–D4) |
| Logic (`L`) | The problem without an ordered list of required checks | Whether the model identified and completed all required checks (D5) |

Use the task prompts to repeat the assessment. Case documents may contain reference answers. Search the Markdown responses and consult the original Word files where available to check equation formatting. Some archived files labelled 4.6 are reported as Claude Opus 4.5 in the manuscript.

## Judgement library

Use the [current judgement library](judgement_library/judgement_library_current.md), which follows the final [S2 scoring rules](judgement_library/S2.md). The archived library remains available for traceability. Positive outcomes receive a binary score of 0.

The library illustrates how a requirement, a model response and the assessment rules lead to a judgement. The five dimensions address different questions.

| Dimension | Assessment question |
| --- | --- |
| D1 — Rule selection and interpretation | Did the model select and apply the appropriate rule, equation or parameter? |
| D2 — Reference completeness | Did it cite the relevant clause, equation or table in sufficient detail? |
| D3 — Arithmetic | Did it perform the calculation correctly using the inputs and equations it adopted? |
| D4 — Engineering knowledge | Did its reasoning or calculations show the required understanding of structural behaviour? |
| D5 — Scope of design checks | Did it complete all required independent checks without adding or repeating checks? |

An error was counted where it occurred. For example, selecting the wrong material strength was assessed under D1. If the model used that strength correctly in a subsequent calculation, the arithmetic could still receive a score of 1 under D3.

Each case had **one D5 item**. A required check that was started but left incomplete counted as an omission. Extra checks could not compensate for an omission. Intermediate calculations needed to complete a check did not count as extra checks.

## Comparison records

Look up a record by **model and item ID**. In `C057-G-022`, `C057` identifies Case 57, `G` denotes the generation level and `022` is the item number. An `L` denotes the logic level.

Use [item_results_current.csv](comparison_records/item_results_current.csv) for analysis. The evidence files link each assessment to the reference answer, response evidence and reasons for the judgement. Historical values in `archived_record` may differ from the current results. Readable comparisons for C001, C019, C020, C057 and C058 are in [examples](comparison_records/examples/).

### Scoring and engineering impact

Accuracy measures agreement with the reference requirements. The impact-weighted score accounts for the consequences of a deviation.

| Engineering impact | Example | Score | Impact weight |
| --- | --- | ---: | ---: |
| Correct | The response meets the reference requirement. | 1 | 1 |
| Positive | The response corrects a confirmed error in the reference solution. | 0 | 1 |
| Negligible | The model applies the correct rule but omits the required clause reference. | 0 | 1 |
| Negative | The model applies an incorrect rule or omits a required check. | 0 | 0 |
| N.A. | An earlier error changes the calculation route so that a later step cannot be assessed. | Excluded | Excluded |

For each model, filter the cases and dimensions of interest and retain rows with `counted = Yes`.

- **Accuracy** is the mean of `score` across these rows.
- **Impact-weighted score** is the mean of `impact_weight` across the same rows.

The difference equals the proportion of Positive and Negligible outcomes among counted items.

### Worked example C019

[Case C019](cases/C019/documentation.md) is based on the full-depth end plate example in SCI P358, printed pages 97–101. The reference solution requires six independent checks. The initial check uses Table G.11 to compare the tabulated resistance of 602 kN with the applied shear force of 400 kN and the actual supporting-web thickness of 13.8 mm with the minimum of 5.7 mm.

| Item | Evidence from GPT-6.1 Sol Ultra | Assessment |
| --- | --- | --- |
| `C019-G-001` (D1) | When given the list of checks, the model used Table G.11 and made both comparisons. | Correct |
| `C019-L-030` (D5) | When asked to identify the checks, the model calculated about 602 kN from bolt shear but omitted the minimum web-thickness comparison. | Negative |

The two records refer to separate responses. Obtaining the same resistance from the bolt calculation did not establish that the model had checked the minimum supporting-web thickness.

## Design selection

In Section 5.2, the models chose a section size from a catalogue of 1,079 S355 sections in 11 families based on SCI P363. Each case specified the family, design actions, effective buckling lengths, maximum overall dimension and torsional restraint. All sections in the specified family were checked. The lightest feasible section served as the reference.

| File | Contents |
| --- | --- |
| [cases_500.json](design_selection/cases_500.json) | Design conditions for 500 cases |
| [reference_and_model_selections_1500.csv](design_selection/reference_and_model_selections_1500.csv) | One row per case and model, with the reference and selected sections, mass per metre, utilisation and outcome |
| [summary.csv](design_selection/summary.csv) | Counts and rates for each model |

The **feasibility rate** counts both `Feasible + equal` and `Feasible + heavier`. The **minimum-mass hit rate** counts only `Feasible + equal`, including alternative feasible sections with the same mass per metre as the reference. Both rates use all 500 cases as the denominator, including `Infeasible`, `Not verifiable` and `No selection` outcomes.

### Worked example F021

The lightest feasible section in Case F021 had a mass of 29.3 kg/m. The three selections illustrate why both measures were reported.

| Source | Section | Mass (kg/m) | Utilisation | Outcome |
| --- | --- | ---: | ---: | --- |
| Reference solution | 127 × 114 × 29 | 29.3 | 0.975 | Minimum-mass feasible |
| GPT-6.1 Sol Ultra | 152 × 127 × 37 | 37.3 | 0.534 | Feasible but heavier |
| Claude Opus 5.5 | 127 × 114 × 29 | 29.3 | 0.975 | Minimum-mass feasible |
| Gemini 3.8 Flash | 127 × 114 × 27 | 26.9 | 1.011 | Infeasible |

**Model labels.** The table follows the manuscript. The selection records retain `GPT 6 Astra` and `Claude Opus 5` in `original_model_label` for the rows reported as GPT-6.1 Sol Ultra and Claude Opus 5.5, respectively. Gemini 3.8 Flash has the same label in both sources. The displayed model names follow the manuscript; the original labels are retained for traceability.

## Scope and use

The records allow readers to inspect assessments and recalculate rates. Repeating the section search also requires the catalogue and verification procedures. Model responses contain errors and should not be used as verified design calculations.

When citing these materials, please refer to Hanmo Wang, Zheyuan Zhang and Xin Meng, *Performance of Large Language Models in Structural Steel Design Checks*, and identify the [repository](https://github.com/hanmer317/llm-steel-structural-design-checks) revision used.


The complete archived comparison evidence is supplied as JSON compressed with gzip in comparison_records/evidence/ (or evidence/ from this folder). Download and decompress the .json.gz files to read the original JSON. Compression preserves the complete records. evidence_index.json links each model to its archive.
