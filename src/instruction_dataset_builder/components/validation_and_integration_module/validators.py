"""Pre- and post-conditions for Validation and Integration Module.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from instruction_dataset_builder.components.validation_and_integration_module.config import ValidationAndIntegrationModuleConfig
from instruction_dataset_builder.components.validation_and_integration_module.errors import ValidationAndIntegrationModuleContractViolation
from instruction_dataset_builder.components.validation_and_integration_module.models import ValidationAndIntegrationModuleInput


def validate_input(ctx, config: ValidationAndIntegrationModuleConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise ValidationAndIntegrationModuleContractViolation(
            "too many candidates for validation_and_integration_module",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: ValidationAndIntegrationModuleInput, config: ValidationAndIntegrationModuleConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise ValidationAndIntegrationModuleContractViolation("duplicate candidate ids after validation_and_integration_module")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise ValidationAndIntegrationModuleContractViolation(
                "validation_and_integration_module introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise ValidationAndIntegrationModuleContractViolation("validation_and_integration_module produced an unsorted ranking")
