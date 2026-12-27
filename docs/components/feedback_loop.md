# Feedback Loop

Continuously refines the dataset based on performance metrics and user feedback.

| Property | Value |
|---|---|
| Stage | `feedback_loop` |
| Role | `enrich` |
| Interface | `process(ctx) -> None` |
| Critical | no |
| Source | `src/instruction_dataset_builder/components/feedback_loop/` |
| Tests | `tests/unit/components/test_component_feedback_loop.py` |

## Behaviour

Annotates candidates with structural features and collapses exact duplicates.

## Contract

- Input is bounded by `max_input_candidates`.
- Output contains no duplicate ids.
- Never introduces candidate ids that were not in its input.
- Ordering is preserved or intentionally changed per role.

## On failure

Run degrades; candidates continue without annotations.

## Metrics

- `component_feedback_loop_runs_total`
- `component_feedback_loop_candidates_out` (histogram)
- `component_feedback_loop_removed_total`
