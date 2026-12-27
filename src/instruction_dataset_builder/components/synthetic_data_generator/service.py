"""Synthetic Data Generator service.

Role: ``answer``. Assembles a citation-backed answer, or abstains when evidence is insufficient.

Responsibility (from the architecture specification):
    Uses pre-trained models to generate additional instruction examples, ensuring coverage of underrepresented areas.

The service specialises :class:`AnswerStage` and wraps it with this
component's contract checks, metrics, and per-run report.
"""

from __future__ import annotations

from instruction_dataset_builder.components.synthetic_data_generator.config import CONFIG, SyntheticDataGeneratorConfig
from instruction_dataset_builder.components.synthetic_data_generator.models import SyntheticDataGeneratorInput, SyntheticDataGeneratorReport
from instruction_dataset_builder.components.synthetic_data_generator.validators import validate_input, validate_output
from instruction_dataset_builder.stages.answer import AnswerStage

METRIC_PREFIX = "component_synthetic_data_generator"
RUNS = f"{METRIC_PREFIX}_runs_total"
CANDIDATES_OUT = f"{METRIC_PREFIX}_candidates_out"
REMOVED = f"{METRIC_PREFIX}_removed_total"


def record_metrics(metrics, report: SyntheticDataGeneratorReport) -> None:
    if metrics is None:
        return
    metrics.inc(RUNS)
    metrics.observe(CANDIDATES_OUT, report.candidates_out)
    if report.removed:
        metrics.inc(REMOVED, len(report.removed))


class SyntheticDataGeneratorService(AnswerStage):
    def __init__(self, services, config: SyntheticDataGeneratorConfig = CONFIG) -> None:
        super().__init__(config.name, services, description=config.responsibility)
        self.config = config

    def process(self, ctx) -> None:
        validate_input(ctx, self.config)
        before = SyntheticDataGeneratorInput.from_context(ctx)
        super().process(ctx)
        if ctx.halted and not ctx.candidates:
            report = SyntheticDataGeneratorReport.diff(self.name, before, [], halted=True)
        else:
            validate_output(ctx, before, self.config)
            report = SyntheticDataGeneratorReport.diff(self.name, before, [c.doc_id for c in ctx.candidates])
        ctx.metadata.setdefault("reports", {})[self.name] = report.to_dict()
        record_metrics(self.services.metrics, report)

    def describe(self) -> dict:
        info = super().describe()
        info.update({"display_name": self.config.display_name, "interface": self.config.interface})
        return info
