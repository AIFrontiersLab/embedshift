"""Crowdsourcing Platform service.

Role: ``score``. Blends upstream prior scores with query-aware relevance and reorders candidates.

Responsibility (from the architecture specification):
    Collects raw instruction examples from users, with initial filtering for relevance and appropriateness.

The service specialises :class:`ScoreStage` and wraps it with this
component's contract checks, metrics, and per-run report.
"""

from __future__ import annotations

from instruction_dataset_builder.components.crowdsourcing_platform.config import CONFIG, CrowdsourcingPlatformConfig
from instruction_dataset_builder.components.crowdsourcing_platform.models import CrowdsourcingPlatformInput, CrowdsourcingPlatformReport
from instruction_dataset_builder.components.crowdsourcing_platform.validators import validate_input, validate_output
from instruction_dataset_builder.stages.score import ScoreStage

METRIC_PREFIX = "component_crowdsourcing_platform"
RUNS = f"{METRIC_PREFIX}_runs_total"
CANDIDATES_OUT = f"{METRIC_PREFIX}_candidates_out"
REMOVED = f"{METRIC_PREFIX}_removed_total"


def record_metrics(metrics, report: CrowdsourcingPlatformReport) -> None:
    if metrics is None:
        return
    metrics.inc(RUNS)
    metrics.observe(CANDIDATES_OUT, report.candidates_out)
    if report.removed:
        metrics.inc(REMOVED, len(report.removed))


class CrowdsourcingPlatformService(ScoreStage):
    def __init__(self, services, config: CrowdsourcingPlatformConfig = CONFIG) -> None:
        super().__init__(config.name, services, description=config.responsibility)
        self.config = config

    def process(self, ctx) -> None:
        validate_input(ctx, self.config)
        before = CrowdsourcingPlatformInput.from_context(ctx)
        super().process(ctx)
        if ctx.halted and not ctx.candidates:
            report = CrowdsourcingPlatformReport.diff(self.name, before, [], halted=True)
        else:
            validate_output(ctx, before, self.config)
            report = CrowdsourcingPlatformReport.diff(self.name, before, [c.doc_id for c in ctx.candidates])
        ctx.metadata.setdefault("reports", {})[self.name] = report.to_dict()
        record_metrics(self.services.metrics, report)

    def describe(self) -> dict:
        info = super().describe()
        info.update({"display_name": self.config.display_name, "interface": self.config.interface})
        return info
