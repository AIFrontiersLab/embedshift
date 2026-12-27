# Validation and Integration Module

Validates and integrates data from both sources, ensuring consistency, diversity, and quality.

| Property | Value |
|---|---|
| Stage | `validation_and_integration_module` |
| Role | `enrich` |
| Interface | `process(ctx) -> None` |
| Critical | no |
| Source | `src/instruction_dataset_builder/components/validation_and_integration_module/` |
| Tests | `tests/unit/components/test_component_validation_and_integration_module.py` |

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

- `component_validation_and_integration_module_runs_total`
- `component_validation_and_integration_module_candidates_out` (histogram)
- `component_validation_and_integration_module_removed_total`
