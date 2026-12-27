"""Errors raised by Validation and Integration Module. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from instruction_dataset_builder.kernel.errors import StageError


class ValidationAndIntegrationModuleError(StageError):
    code = "validation_and_integration_module_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("validation_and_integration_module", message, retryable=retryable, details=details)


class ValidationAndIntegrationModuleContractViolation(ValidationAndIntegrationModuleError):
    code = "validation_and_integration_module_contract_violation"
