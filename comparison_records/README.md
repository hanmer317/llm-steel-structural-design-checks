# Evaluation items and comparisons

Use `item_results_current.csv` for analysis and `evidence_index.json` and the seven files in `evidence/` to inspect the underlying evidence. The reference-answer files retain the extraction-stage item lists. Model-specific reassessments may add or reassign items, so the current model-level results determine the reported dimension and inclusion status. The source evidence coverage file reports the number of current items linked to archived comparison evidence.

Some historical records were initially AI-assessed. Inclusion here does not imply every item received independent manual validation. The manual validation sample in Table 3 is a separate, previously completed author review. The table's 96.7% score-assignment and 96.0% engineering-impact agreement rates are not recalculated from final corrected records.


The complete archived comparison evidence is supplied as JSON compressed with gzip in comparison_records/evidence/ (or evidence/ from this folder). Download and decompress the .json.gz files to read the original JSON. Compression preserves the complete records. evidence_index.json links each model to its archive.
