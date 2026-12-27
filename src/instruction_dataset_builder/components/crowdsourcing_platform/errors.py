"""Errors raised by Crowdsourcing Platform. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from instruction_dataset_builder.kernel.errors import StageError


class CrowdsourcingPlatformError(StageError):
    code = "crowdsourcing_platform_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("crowdsourcing_platform", message, retryable=retryable, details=details)


class CrowdsourcingPlatformContractViolation(CrowdsourcingPlatformError):
    code = "crowdsourcing_platform_contract_violation"
