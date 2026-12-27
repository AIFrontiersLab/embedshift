"""Pre- and post-conditions for Crowdsourcing Platform.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from instruction_dataset_builder.components.crowdsourcing_platform.config import CrowdsourcingPlatformConfig
from instruction_dataset_builder.components.crowdsourcing_platform.errors import CrowdsourcingPlatformContractViolation
from instruction_dataset_builder.components.crowdsourcing_platform.models import CrowdsourcingPlatformInput


def validate_input(ctx, config: CrowdsourcingPlatformConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise CrowdsourcingPlatformContractViolation(
            "too many candidates for crowdsourcing_platform",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: CrowdsourcingPlatformInput, config: CrowdsourcingPlatformConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise CrowdsourcingPlatformContractViolation("duplicate candidate ids after crowdsourcing_platform")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise CrowdsourcingPlatformContractViolation(
                "crowdsourcing_platform introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise CrowdsourcingPlatformContractViolation("crowdsourcing_platform produced an unsorted ranking")
