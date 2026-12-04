# Market Intelligence | AI Agent Skills Portfolio

A hands-on AI product management and engineering portfolio demonstrating how repeatable research and strategic discovery workflows can become reusable, versioned AI capabilities.

**The problem:** AI-assisted research can produce interesting discoveries, but it can also overstate weak evidence, lose context across sessions, and create inconsistent outputs. This project demonstrates a modular approach: discover broadly, preserve useful observations, distinguish evidence from inference, and route consequential decisions through human review.

This is a standalone, sanitized demonstration using newly authored fictional workplace-software examples. It contains no proprietary research, customer data, business strategy, private source lists, credentials or private repository history.

## What is implemented

| Capability | Example |
| --- | --- |
| Market radar | [Discover developments and research leads](skills/market-radar/SKILL.md) |
| Audience research | [Identify needs and jobs to be done](skills/audience-insights/SKILL.md) |
| Competitive research | [Compare observable product offerings](skills/competitive-landscape/SKILL.md) |
| Opportunity synthesis | [Turn observations into testable ideas](skills/opportunity-discovery/SKILL.md) |
| Evidence review | [Assess claims without suppressing discovery](skills/evidence-review/SKILL.md) |

- A [skill development lifecycle](docs/skill-development.md), reusable [skill template](templates/skill/SKILL.md), and structured [prediction contract](schemas/prediction.schema.json).
- Twelve newly authored, labeled synthetic benchmark cases, blinded export, offline scorer, Python tests and GitHub Actions CI.
- Distinct measures for factual integrity and discovery value; human judgment remains necessary for relevance, novelty and strategic usefulness.

## Architecture

```mermaid
flowchart LR
    A[Research inputs] --> B[Discovery skills]
    B --> C[Opportunity synthesis]
    C --> D[Evidence review]
    D --> E[Human prioritization]
    E --> F[Experiments and decisions]
    E --> G[Feedback and regression cases]
    G --> B
```

## Try it (Python 3.10+, no dependencies)

```sh
python -m unittest discover -s tests -v
python -m scripts.benchmark validate
python -m scripts.benchmark export --output blind.json
```

Give only the blind export to an isolated LLM session and request predictions in JSONL format. Save the unedited responses to predictions.jsonl. Then score outside the model session:

```sh
python -m scripts.benchmark score --predictions predictions.jsonl --output report.json
```

Read the [benchmark guide](docs/evaluation.md) for the output contract, metrics, and limitations. The unit tests exercise the scorer with synthetic fixtures and deliberately incorrect outputs; these are not model benchmark results.

## Current scope

Implemented: portable skill instructions, metadata, evidence classification, synthetic evaluation, deterministic validation and CI configuration. The skills are intended to be supplied to an AI runtime with their required context. No live provider integration, automated web retrieval, deployment, measured time savings, or model-quality results are claimed. Runtime discovery, independently adjudicated labels, real-world evaluation and orchestration are future work.

## Product management takeaway

Treat AI capabilities as durable product assets: define outcomes, encode repeatable workflows, separate model judgment from deterministic checks, test behavior against representative cases, and improve through feedback. The goal is not simply more automation; it is better decisions with traceable evidence.
