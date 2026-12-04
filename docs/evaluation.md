# Evidence review benchmark
The benchmark measures categorical verdict accuracy and structured evidence handling on 12 fictional cases. It does not measure complete research quality or validate market opportunities.

**Workflow:** validate dataset, export blind inputs, invoke the model in an isolated context, preserve raw outputs, score separately, inspect failures. The output must contain one JSONL object per case with case_id, verdict, issue_codes, evidence_ids, retained_observation, rationale, next_action. See schemas/prediction.schema.json; Python additionally checks allowed issue codes and evidence membership. Labels are never supplied in the export.

**Provisional demonstration gates:** >=90% verdict accuracy; 100% output compliance; 100% critical case detection (correct verdict plus required issue codes and evidence); zero false approvals; complete set of 12 cases. Invalid or missing records count against accuracy. Duplicate IDs are rejected. Incorrect free-text reasoning can still pass the automated checks: a human must judge corrected observations, relevance, novelty, plausibility and opportunity usefulness.

**Example:** One discussion with 40 replies is an interesting lead. It does not establish growth. The appropriate verdict is revise, preserving the underlying observation and recommending a comparable historical check.

**Separation of concerns:** discovery can retain weak signals or creative hypotheses as such. Evidence review evaluates the specific claim; it must not automatically discard valuable observations. A benchmark pass is never production approval.

**Limitations:** All evidence is synthetic, labels are authored not independently adjudicated, and no model has been run. For a formal comparison, freeze independently reviewed labels, use separate held-out cases, measure actual model outputs across repeat runs, record model/runtime/settings/commit/cost/latency, and review free-text quality. Unit-test oracle responses are test stubs, not model results.
