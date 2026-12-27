"""Pre- and post-conditions for Synthetic Data Generator.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from instruction_dataset_builder.components.synthetic_data_generator.config import SyntheticDataGeneratorConfig
from instruction_dataset_builder.components.synthetic_data_generator.errors import SyntheticDataGeneratorContractViolation
from instruction_dataset_builder.components.synthetic_data_generator.models import SyntheticDataGeneratorInput


def validate_input(ctx, config: SyntheticDataGeneratorConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise SyntheticDataGeneratorContractViolation(
            "too many candidates for synthetic_data_generator",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: SyntheticDataGeneratorInput, config: SyntheticDataGeneratorConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise SyntheticDataGeneratorContractViolation("duplicate candidate ids after synthetic_data_generator")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise SyntheticDataGeneratorContractViolation(
                "synthetic_data_generator introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise SyntheticDataGeneratorContractViolation("synthetic_data_generator produced an unsorted ranking")
