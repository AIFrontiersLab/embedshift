# Instruction Dataset Builder

Building Robust Instruction Datasets: A Comparative Study of Approaches

[![CI](https://img.shields.io/badge/ci-pytest-blue)](.github/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Dependencies](https://img.shields.io/badge/runtime%20deps-zero-brightgreen)
![Architecture](https://img.shields.io/badge/architecture-hexagonal-purple)

This repository implements **Instruction Dataset Builder** as **Hybrid Data Pipeline with Continuous Feedback**. The concept path centres on **Crowdsourcing Platform**, **Synthetic Data Generator**, **Validation and Integration Module**, and **Feedback Loop**. In this design, scoring and ordering stay behind swappable ports, answers are assembled only from surviving evidence, and candidates can be annotated without coupling to infrastructure. The runtime uses only the Python standard library, so every behaviour in this README can be run and tested on a laptop in seconds.

## Contents

- [Why this exists](#why-this-exists)
- [Architecture at a glance](#architecture-at-a-glance)
- [Pipeline stages](#pipeline-stages)
- [Components](#components)
- [Quick start](#quick-start)
- [HTTP API](#http-api)
- [Configuration](#configuration)
- [Governance model](#governance-model)
- [Resilience model](#resilience-model)
- [Observability](#observability)
- [Design trade-offs](#design-trade-offs)
- [Failure modes](#failure-modes)
- [Project layout](#project-layout)
- [Testing strategy](#testing-strategy)
- [Extending the pipeline](#extending-the-pipeline)
- [Deployment](#deployment)
- [Design integrity](#design-integrity)
- [Limitations](#limitations)

## Why this exists

Create a diverse, validated set of instruction examples for fine-tuning AI models, ensuring comprehensiveness, representativeness, bias mitigation, scalability, and ease of updates.

The hybrid approach to building instruction datasets offers a balanced solution that leverages the strengths of both crowdsourced and synthetic data. This method ensures a diverse, high-quality dataset that is adaptable to a wide range of AI tasks, while also being scalable and easy to update through continuous feedback.

Most write-ups of Hybrid Data Pipeline with Continuous Feedback stop at a box diagram. This repository goes further: every box is a module, every arrow is a port, and every failure mode named in the design has a test that injects it.

## Architecture at a glance

**Instruction Dataset Builder** follows **Hybrid Data Pipeline with Continuous Feedback**.

Concept components and how they collaborate:

- **Crowdsourcing Platform** (`score`): Collects raw instruction examples from users, with initial filtering for relevance and appropriateness.

- **Synthetic Data Generator** (`answer`): Uses pre-trained models to generate additional instruction examples, ensuring coverage of underrepresented areas.

- **Validation and Integration Module** (`enrich`): Validates and integrates data from both sources, ensuring consistency, diversity, and quality.

- **Feedback Loop** (`enrich`): Continuously refines the dataset based on performance metrics and user feedback.

The service is hexagonal: inbound adapters (HTTP, CLI) drive an application bus; domain rules and stage strategies sit inside; outbound adapters implement ports for persistence, corpus access, caching, events, and audit. Only `container.py` wires concrete classes.

```mermaid
flowchart TB
    subgraph Inbound[Inbound adapters]
        http[WSGI HTTP API]
        cli[CLI]
    end
    subgraph Application
        bus[Message bus] --> handlers[Use-case handlers]
        handlers --> orch[Orchestrator]
        handlers --> uow[Unit of work]
    end
    subgraph Core[Domain + stages]
        stages[Stage strategies] --> domain[Domain model and rules]
        components[Concept components] --> stages
    end
    subgraph CrossCutting[Cross-cutting]
        res[Resilience]
        gov[Governance]
        obs[Observability]
        wf[Workflows]
    end
    subgraph Outbound[Outbound adapters]
        repo[Run repositories]
        corpus[Corpus]
        cache[TTL cache]
        events[Event bus]
        audit[Audit sinks]
    end
    http --> bus
    cli --> bus
    orch --> stages
    orch --> res
    orch --> obs
    orch --> wf
    stages --> gov
    stages -. ports .-> Outbound
    uow -. ports .-> repo
```

### Request flow

```mermaid
flowchart LR
    client([Client]) --> api[HTTP / CLI adapter]
    api --> bus[[Message bus]]
    bus --> orch{{Orchestrator}}
    orch --> s0["Intake<br/><i>ingest</i>"]
    s0 --> s1["Corpus Retrieval<br/><i>retrieve</i>"]
    s1 --> s2["Validation and Integration Module<br/><i>enrich</i>"]
    s2 --> s3["Feedback Loop<br/><i>enrich</i>"]
    s3 --> s4["Ranking Cache<br/><i>cache</i>"]
    s4 --> s5["Crowdsourcing Platform<br/><i>score</i>"]
    s5 --> s6["Graceful Fallback<br/><i>fallback</i>"]
    s6 --> s7["Access Policy<br/><i>policy</i>"]
    s7 --> s8["Token Budget Governor<br/><i>budget</i>"]
    s8 --> s9["Synthetic Data Generator<br/><i>answer</i>"]
    s9 --> out([Outcome: answer or abstain])
    orch -.-> obs[(Metrics / traces / audit)]
    orch -.-> store[(Run repository)]
```

### Data flow

1. The system collects data from the crowdsourcing platform and the synthetic generator. The validation module processes this data to ensure quality and diversity before integrating it into the final dataset. A feedback loop allows for ongoing improvements.

## Pipeline stages

For **Instruction Dataset Builder**, the default stage order is `intake`, `corpus_retrieval`, `validation_and_integration_module`, `feedback_loop`, `ranking_cache`, `crowdsourcing_platform`, `graceful_fallback`, `access_policy`, `token_budget_governor`, and `synthetic_data_generator`. Stages are ordered by role so ingest comes first, policy and budget gates sit before release, and answer assembly is last. Override the topology with `pipeline.stages` in any profile or `INSTRUCTION_DATASET_BUILDER_PIPELINE__STAGES`.

| # | Stage | Role | Critical | Source |
|---|---|---|---|---|
| 1 | `intake` (Intake) | `ingest` | yes | built-in |
| 2 | `corpus_retrieval` (Corpus Retrieval) | `retrieve` | no | built-in |
| 3 | `validation_and_integration_module` (Validation and Integration Module) | `enrich` | no | [component](docs/components/validation_and_integration_module.md) |
| 4 | `feedback_loop` (Feedback Loop) | `enrich` | no | [component](docs/components/feedback_loop.md) |
| 5 | `ranking_cache` (Ranking Cache) | `cache` | no | [component](docs/components/ranking_cache.md) |
| 6 | `crowdsourcing_platform` (Crowdsourcing Platform) | `score` | no | [component](docs/components/crowdsourcing_platform.md) |
| 7 | `graceful_fallback` (Graceful Fallback) | `fallback` | no | built-in |
| 8 | `access_policy` (Access Policy) | `policy` | yes | built-in |
| 9 | `token_budget_governor` (Token Budget Governor) | `budget` | no | [component](docs/components/token_budget_governor.md) |
| 10 | `synthetic_data_generator` (Synthetic Data Generator) | `answer` | yes | [component](docs/components/synthetic_data_generator.md) |

## Components

| Component | Role | Responsibility |
|---|---|---|
| [Crowdsourcing Platform](docs/components/crowdsourcing_platform.md) | `score` | Collects raw instruction examples from users, with initial filtering for relevance and appropriateness. |
| [Synthetic Data Generator](docs/components/synthetic_data_generator.md) | `answer` | Uses pre-trained models to generate additional instruction examples, ensuring coverage of underrepresented areas. |
| [Validation and Integration Module](docs/components/validation_and_integration_module.md) | `enrich` | Validates and integrates data from both sources, ensuring consistency, diversity, and quality. |
| [Feedback Loop](docs/components/feedback_loop.md) | `enrich` | Continuously refines the dataset based on performance metrics and user feedback. |
| [Ranking Cache](docs/components/ranking_cache.md) | `cache` | Short-circuits repeated identical requests with a TTL-bounded ranking cache keyed by principal. |
| [Token Budget Governor](docs/components/token_budget_governor.md) | `budget` | Enforces per-request and global token ceilings before evidence reaches the answer stage. |

Concept modules for **Instruction Dataset Builder** live under `src/instruction_dataset_builder/components/` (`crowdsourcing_platform/`, `synthetic_data_generator/`, `validation_and_integration_module/`, and `feedback_loop/`). Each folder owns its config, port, service, validators, models, metrics, errors, and registry adapter.

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
make test
python -m instruction_dataset_builder describe
python -m instruction_dataset_builder run examples/requests/governed_query.json
python -m instruction_dataset_builder serve --port 8080
```

Library use for **Instruction Dataset Builder**:

```python
from instruction_dataset_builder import build_container
from instruction_dataset_builder.application.commands import RunPipeline

container = build_container()
outcome = container.bus.handle(RunPipeline(request={
    "query": 'How does Instruction Dataset Builder address: Create diverse, validated instruction examples?',
    "principal": {"subject": "alice", "roles": ["reader"], "groups": ["eng"]},
    "candidates": [{"doc_id": "a", "text": 'Create diverse, validated instruction examples.', "score": 0.8}],
}))
print(outcome["status"], outcome.get("answer"))
```

## HTTP API

| Method | Path | Purpose |
|---|---|---|
| GET | `/healthz` | Liveness for **Instruction Dataset Builder** |
| GET | `/readyz` | Readiness (stages loaded, breakers closed, hooks healthy) |
| GET | `/metrics` | Prometheus exposition for this service |
| GET | `/v1/pipeline` | Stage topology for `instruction_dataset_builder` |
| POST | `/v1/runs` | Execute a run of this pipeline |
| GET | `/v1/runs` | Recent run summaries |
| GET | `/v1/runs/{run_id}` | Full run record including checkpoints |

A run returns HTTP `200` when completed or abstained. Errors share one envelope: `{"error": {"code", "message", "details"}, "request_id"}`. Full reference: [docs/api/http.md](docs/api/http.md) and [docs/api/openapi.yaml](docs/api/openapi.yaml).

## Configuration

Configuration for **Instruction Dataset Builder** follows precedence: code defaults < TOML profile (`--config` or `INSTRUCTION_DATASET_BUILDER_CONFIG`) < environment (`INSTRUCTION_DATASET_BUILDER_<SECTION>__<KEY>`). Unknown keys are rejected at startup.

Knobs that matter most for this design: `INSTRUCTION_DATASET_BUILDER_PIPELINE__TOP_K`, `INSTRUCTION_DATASET_BUILDER_CACHE__ENABLED`, `INSTRUCTION_DATASET_BUILDER_BUDGET__DEFAULT_TOKENS`, and `INSTRUCTION_DATASET_BUILDER_GOVERNANCE__REDACT_PII`.

```bash
INSTRUCTION_DATASET_BUILDER_PIPELINE__TOP_K=5 INSTRUCTION_DATASET_BUILDER_CACHE__ENABLED=false python -m instruction_dataset_builder config
```

Profiles: [`config/default.toml`](config/default.toml), `development.toml`, `production.toml`, `test.toml`. Reference: [docs/api/configuration.md](docs/api/configuration.md).

## Governance model

Governance for **Instruction Dataset Builder** is enforced by the stages in this pipeline (`budget` and `policy`).

- **Operation authorization:** callers need `run:create` before they can drive **Instruction Dataset Builder**.
- **Fail-closed access policy:** tenant, clearance, and ACL checks deny by default; if the policy stage fails, no candidate survives.
- **PII redaction:** e-mail, phone, SSN, and card numbers are redacted before text reaches answer assembly in **Instruction Dataset Builder**.
- **Budgets:** per-request token budgets are bounded by a hard ceiling before evidence is released.
- **Evidence-backed release:** answer assembly abstains when surviving evidence is insufficient for **Instruction Dataset Builder**.

Details: [docs/architecture/governance.md](docs/architecture/governance.md), [docs/architecture/security.md](docs/architecture/security.md).

## Resilience model

**Instruction Dataset Builder** treats `intake`, `access_policy`, and `synthetic_data_generator` as critical (failure stops or fails closed). Non-critical stages such as `corpus_retrieval`, `validation_and_integration_module`, `feedback_loop`, `ranking_cache`, and `crowdsourcing_platform` degrade and continue when possible.

| Mechanism | Scope | Behaviour for this service |
|---|---|---|
| Circuit breaker | per stage | closed → open after N failures → half-open after reset |
| Retry | per stage call | exponential backoff, retryable errors only |
| Deadline | per stage | overruns are flagged in events and metrics |
| Bulkhead | per process | rejects work beyond the in-flight limit |
| Rate limiter | per tenant | token bucket on mutating HTTP calls |
| Fallback | pipeline | restores prior-score order when a non-critical stage degrades |

```mermaid
stateDiagram-v2
    [*] --> closed
    closed --> open: failures >= threshold
    open --> half_open: reset timeout elapsed
    half_open --> closed: probe succeeds
    half_open --> open: probe fails
```

Details: [docs/architecture/resilience.md](docs/architecture/resilience.md).

## Observability

Observability is first-class for **Instruction Dataset Builder**:

- Structured JSON logs with run and request ids.
- In-process tracing with nested spans (`run` → `stage:<name>`).
- Prometheus metrics: `pipeline_runs_total`, `stage_executions_total`, `stage_duration_ms`, plus `component_crowdsourcing_platform_runs_total`, `component_synthetic_data_generator_runs_total`, `component_validation_and_integration_module_runs_total`, and `component_feedback_loop_runs_total`.
- Per-stage checkpoints stored with every run record.
- Domain events on an internal bus (`run.started`, `run.completed`, `run.abstained`, `run.failed`, `stage.degraded`, and `candidate.denied`).

## Design trade-offs

See [docs/trade-offs.md](docs/trade-offs.md).

The structural decisions are recorded as ADRs in [docs/adr/](docs/adr/).

## Failure modes


Per-stage behaviour in this repository:
| Stage | Role | On failure |
|---|---|---|
| `intake` (Intake) | `ingest` | Run fails; the request never reaches retrieval. |
| `corpus_retrieval` (Corpus Retrieval) | `retrieve` | Run degrades; supplied candidates (if any) continue. |
| `validation_and_integration_module` (Validation and Integration Module) | `enrich` | Run degrades; candidates continue without annotations. |
| `feedback_loop` (Feedback Loop) | `enrich` | Run degrades; candidates continue without annotations. |
| `ranking_cache` (Ranking Cache) | `cache` | Run degrades; the request is treated as a cache miss. |
| `crowdsourcing_platform` (Crowdsourcing Platform) | `score` | Run degrades; fallback restores upstream prior order. |
| `graceful_fallback` (Graceful Fallback) | `fallback` | Run degrades; ordering from the last healthy stage is kept. |
| `access_policy` (Access Policy) | `policy` | Run fails closed: no candidates survive, the run abstains with `policy_unavailable`. |
| `token_budget_governor` (Token Budget Governor) | `budget` | Run degrades; the answer stage still applies `top_k`. |
| `synthetic_data_generator` (Synthetic Data Generator) | `answer` | Run fails with `stage_failure:<name>`. |

These behaviours are listed in [docs/failure-modes.md](docs/failure-modes.md) and exercised in `tests/integration/test_degradation.py`.

## Project layout

```text
src/instruction_dataset_builder/
├── kernel/          # Result, errors, ids, clock, specification helpers
├── config/          # typed settings, TOML + env loader
├── domain/          # entities, policies, and invariants for Instruction Dataset Builder
├── ports/           # protocols the core needs
├── stages/          # role strategies used by this pipeline
├── components/      # concept components for Instruction Dataset Builder
│   ├── crowdsourcing_platform/     # Crowdsourcing Platform (score)
│   ├── synthetic_data_generator/     # Synthetic Data Generator (answer)
│   ├── validation_and_integration_module/     # Validation and Integration Module (enrich)
│   ├── feedback_loop/     # Feedback Loop (enrich)
├── application/     # orchestrator, handlers, bus, unit of work
├── resilience/      # breaker, retry, deadline, bulkhead, rate limiter
├── governance/      # policy engine, budgets, RBAC, redaction
├── observability/   # logging, tracing, metrics, audit, health
├── workflows/       # run state machine and checkpoints
├── plugins/         # stage registry and lifecycle hooks
├── adapters/        # HTTP, CLI, and outbound adapters
├── container.py     # composition root
└── stage_catalog.py # default topology for instruction-dataset-builder
tests/               # unit, integration, contract, property, e2e
docs/                # architecture, ADRs, components, runbooks, API
deploy/              # Kubernetes manifests and Helm chart
examples/            # sample requests and corpus for Instruction Dataset Builder
benchmarks/          # throughput and latency harness
```

## Testing strategy

| Layer | Location | What it proves for **Instruction Dataset Builder** |
|---|---|---|
| Unit | `tests/unit/` | each module in isolation with fake clocks and in-memory adapters |
| Component | `tests/unit/components/` | `test_component_crowdsourcing_platform.py`, `test_component_synthetic_data_generator.py`, `test_component_validation_and_integration_module.py`, and `test_component_feedback_loop.py` honour their contracts |
| Contract | `tests/contract/` | adapters satisfy ports; every registered stage honours the stage contract |
| Integration | `tests/integration/` | orchestrator, HTTP, CLI, budget exhaustion, degradation, and breaker behaviour |
| Property | `tests/property/` | seeded randomized requests never violate ordering or access invariants |
| Scenario | `tests/e2e/` | data-driven scenarios in `tests/fixtures/scenarios.json` |

```bash
make test
make test-fast
make bench
```

## Extending the pipeline

Register a new stage for **Instruction Dataset Builder** without touching the orchestrator:

```python
from instruction_dataset_builder.plugins.registry import StageRegistry
from instruction_dataset_builder.stage_catalog import register_all
from instruction_dataset_builder.stages.base import Stage

class InstructionSignal(Stage):
    role = 'score'
    def process(self, ctx):
        # project-specific enrichment for Instruction Dataset Builder
        for c in ctx.candidates:
            c.score += 0.01
        ctx.candidates.sort(key=lambda c: -c.score)

registry = StageRegistry()
register_all(registry)
registry.register('instruction_signal', 'score', lambda s: InstructionSignal('instruction_signal', s), source="plugin")
```

Then add `'instruction_signal'` to `pipeline.stages`. See
[docs/guides/extending-stages.md](docs/guides/extending-stages.md) and
[examples/custom_stage_plugin.py](examples/custom_stage_plugin.py).

## Deployment

- Container image: [`Dockerfile`](Dockerfile) (non-root, health-checked) for `instruction_dataset_builder`.
- Local stack: [`docker-compose.yml`](docker-compose.yml).
- Kubernetes: [`deploy/k8s/`](deploy/k8s/) (Deployment, Service, HPA, PDB, NetworkPolicy, ConfigMap).
- Helm: [`deploy/helm/instruction-dataset-builder/`](deploy/helm/instruction-dataset-builder/).

```mermaid
flowchart LR
    lb[Ingress / load balancer] --> svc[Service]
    svc --> p1[instruction-dataset-builder pod 1]
    svc --> p2[instruction-dataset-builder pod 2]
    svc --> p3[instruction-dataset-builder pod N]
    hpa[HorizontalPodAutoscaler] -. scales .-> p1
    cm[(ConfigMap: TOML profile)] -.-> p1
    prom[(Prometheus)] -. scrapes /metrics .-> svc
    pvc[(Volume: jsonl runs + audit)] -.-> p1
```

## Design integrity

Design decisions for **Instruction Dataset Builder** are recorded as ADRs under [docs/adr/](docs/adr/). The executable test suite in this repository is the authoritative check of runtime behaviour.

## Limitations

- The reference scorer is lexical (BM25-style). Production deployments should register a learned relevance model behind the same `RelevanceScorer` port.
- Persistence is in-memory or JSON Lines. Use a transactional store behind `RunRepository` for multi-replica deployments of **Instruction Dataset Builder**.
- The event bus and tracer are in-process. Bridge them to your platform's messaging and tracing systems via the provided ports.
- Budget accounting in the reference build is token-oriented; map monetary or tool-call ceilings onto the same budget port for production limits.

## License

MIT. See [LICENSE](LICENSE).
