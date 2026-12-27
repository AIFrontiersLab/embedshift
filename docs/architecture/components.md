# Components (C4 level 3)

| # | Stage | Role | Critical | Source |
|---|---|---|---|---|
| 1 | `intake` (Intake) | `ingest` | yes | built-in |
| 2 | `corpus_retrieval` (Corpus Retrieval) | `retrieve` | no | built-in |
| 3 | `validation_and_integration_module` (Validation and Integration Module) | `enrich` | no | [component](../components/validation_and_integration_module.md) |
| 4 | `feedback_loop` (Feedback Loop) | `enrich` | no | [component](../components/feedback_loop.md) |
| 5 | `ranking_cache` (Ranking Cache) | `cache` | no | [component](../components/ranking_cache.md) |
| 6 | `crowdsourcing_platform` (Crowdsourcing Platform) | `score` | no | [component](../components/crowdsourcing_platform.md) |
| 7 | `graceful_fallback` (Graceful Fallback) | `fallback` | no | built-in |
| 8 | `access_policy` (Access Policy) | `policy` | yes | built-in |
| 9 | `token_budget_governor` (Token Budget Governor) | `budget` | no | [component](../components/token_budget_governor.md) |
| 10 | `synthetic_data_generator` (Synthetic Data Generator) | `answer` | yes | [component](../components/synthetic_data_generator.md) |

Each concept component follows the same internal layout so reviewers can navigate
any of them blind: `config.py`, `port.py`, `service.py`, `validators.py`, `models.py`,
`metrics.py`, `errors.py`, `adapter.py`.
