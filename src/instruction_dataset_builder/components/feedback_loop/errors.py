"""Errors raised by Feedback Loop. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from instruction_dataset_builder.kernel.errors import StageError


class FeedbackLoopError(StageError):
    code = "feedback_loop_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("feedback_loop", message, retryable=retryable, details=details)


class FeedbackLoopContractViolation(FeedbackLoopError):
    code = "feedback_loop_contract_violation"
