# Synthetic Data Generator

Uses pre-trained models to generate additional instruction examples, ensuring coverage of underrepresented areas.

| Property | Value |
|---|---|
| Stage name | `synthetic_data_generator` |
| Role | `answer` |
| Interface | `process(ctx) -> None` |
| Critical | Yes. A failure stops the run. |
| Origin | architecture specification |

## Files

| File | Purpose |
|---|---|
| `config.py` | Frozen configuration dataclass and defaults |
| `service.py` | `SyntheticDataGeneratorService` (role strategy plus contract checks) and metric recording |
| `validators.py` | Pre/post conditions (bounded input, no duplicate or unknown ids, ordering) |
| `models.py` | Input snapshot and per-run report |
| `errors.py` | Component error types (all `StageError` subclasses) |
| `adapter.py` | Port protocol and the factory registered in the stage registry |

## Behaviour

Assembles a citation-backed answer, or abstains when evidence is insufficient.

See also [`docs/components/synthetic_data_generator.md`](../../../../docs/components/synthetic_data_generator.md).
