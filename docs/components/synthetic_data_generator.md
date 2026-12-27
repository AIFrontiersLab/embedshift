# Synthetic Data Generator

Uses pre-trained models to generate additional instruction examples, ensuring coverage of underrepresented areas.

| Property | Value |
|---|---|
| Stage | `synthetic_data_generator` |
| Role | `answer` |
| Interface | `process(ctx) -> None` |
| Critical | yes |
| Source | `src/instruction_dataset_builder/components/synthetic_data_generator/` |
| Tests | `tests/unit/components/test_component_synthetic_data_generator.py` |

## Behaviour

Assembles a citation-backed answer, or abstains when evidence is insufficient.

## Contract

- Input is bounded by `max_input_candidates`.
- Output contains no duplicate ids.
- Never introduces candidate ids that were not in its input.
- Ordering is preserved or intentionally changed per role.

## On failure

Run fails with `stage_failure:<name>`.

## Metrics

- `component_synthetic_data_generator_runs_total`
- `component_synthetic_data_generator_candidates_out` (histogram)
- `component_synthetic_data_generator_removed_total`
