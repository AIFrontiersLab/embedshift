# Crowdsourcing Platform

Collects raw instruction examples from users, with initial filtering for relevance and appropriateness.

| Property | Value |
|---|---|
| Stage | `crowdsourcing_platform` |
| Role | `score` |
| Interface | `process(ctx) -> None` |
| Critical | no |
| Source | `src/instruction_dataset_builder/components/crowdsourcing_platform/` |
| Tests | `tests/unit/components/test_component_crowdsourcing_platform.py` |

## Behaviour

Blends upstream prior scores with query-aware relevance and reorders candidates.

## Contract

- Input is bounded by `max_input_candidates`.
- Output contains no duplicate ids.
- Never introduces candidate ids that were not in its input.
- Output is sorted by descending score.

## On failure

Run degrades; fallback restores upstream prior order.

## Metrics

- `component_crowdsourcing_platform_runs_total`
- `component_crowdsourcing_platform_candidates_out` (histogram)
- `component_crowdsourcing_platform_removed_total`
