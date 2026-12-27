"""Pre- and post-conditions for Feedback Loop.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from instruction_dataset_builder.components.feedback_loop.config import FeedbackLoopConfig
from instruction_dataset_builder.components.feedback_loop.errors import FeedbackLoopContractViolation
from instruction_dataset_builder.components.feedback_loop.models import FeedbackLoopInput


def validate_input(ctx, config: FeedbackLoopConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise FeedbackLoopContractViolation(
            "too many candidates for feedback_loop",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: FeedbackLoopInput, config: FeedbackLoopConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise FeedbackLoopContractViolation("duplicate candidate ids after feedback_loop")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise FeedbackLoopContractViolation(
                "feedback_loop introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise FeedbackLoopContractViolation("feedback_loop produced an unsorted ranking")
