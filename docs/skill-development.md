# Skill development lifecycle

A skill is a reusable instruction and context package, not an autonomous agent or an API integration. An execution runtime supplies tools, context and model access. Keep business logic portable and version it separately from a specific provider.

| Stage | Product and engineering decision | Example: evidence review |
| --- | --- | --- |
| Discovery | Define the user, job, risk and outcome | A researcher needs to retain interesting leads without approving unsupported facts. |
| Skill design | Specify instructions, data contract, constraints and intended use | Distinguish observations from interpretations; return pass/revise/reject, evidence and remediation. |
| Implementation | Separate model reasoning from deterministic checks | LLM interprets evidence; Python checks IDs, types and acceptance gates. |
| Deterministic testing | Validate repeatable rules and failure handling | Reject nonexistent evidence references; count missing responses as failures. |
| Behavioral evaluation | Compare real outputs with independently reviewed labels | Evaluate scoped facts, missing data, unsupported growth and false corroboration. |
| Release review | Inspect CI, behavior, risk and limitations | Review incorrect approvals and whether useful observations survive; do not equate CI with production readiness. |
| Measurement | Track quality, relevance, cost and human effort | Measure verdict accuracy, false approvals, retained useful observations and reviewer time. |
| Iteration | Identify root causes, update version and add regression cases | Improve provenance handling when repeated reporting is mistaken for independent evidence. |

## Definition of done
Document the problem and acceptance criteria; write a canonical SKILL.md with versioned metadata and required sections; add tests and representative cases; run CI; record behavioral evaluation and human review status; submit changes through a reviewed pull request. Record the model, runtime, commit and input version for each live evaluation. A passing unit test is not proof of model reliability.

## Portability
The canonical skills/ directory follows a portable Agent Skills-style structure. A compatible host must be configured to load the skill and its dependencies; alternatively supply the file and required context manually. Do not assume every runtime discovers this directory automatically.
