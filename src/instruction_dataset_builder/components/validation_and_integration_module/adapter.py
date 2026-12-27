"""Port and registry adapter for Validation and Integration Module.

Interface from the architecture specification: ``process(ctx) -> None``
"""

from __future__ import annotations

from typing import Protocol

from instruction_dataset_builder.components.validation_and_integration_module.config import CONFIG
from instruction_dataset_builder.components.validation_and_integration_module.service import ValidationAndIntegrationModuleService
from instruction_dataset_builder.domain.models import PipelineContext

ROLE = CONFIG.role


class ValidationAndIntegrationModulePort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> ValidationAndIntegrationModuleService:
    return ValidationAndIntegrationModuleService(services)
