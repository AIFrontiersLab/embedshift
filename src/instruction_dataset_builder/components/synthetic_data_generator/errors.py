"""Errors raised by Synthetic Data Generator. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from instruction_dataset_builder.kernel.errors import StageError


class SyntheticDataGeneratorError(StageError):
    code = "synthetic_data_generator_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("synthetic_data_generator", message, retryable=retryable, details=details)


class SyntheticDataGeneratorContractViolation(SyntheticDataGeneratorError):
    code = "synthetic_data_generator_contract_violation"
