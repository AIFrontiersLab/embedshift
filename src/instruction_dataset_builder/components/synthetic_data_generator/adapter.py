"""Port and registry adapter for Synthetic Data Generator.

Interface from the architecture specification: ``process(ctx) -> None``
"""

from __future__ import annotations

from typing import Protocol

from instruction_dataset_builder.components.synthetic_data_generator.config import CONFIG
from instruction_dataset_builder.components.synthetic_data_generator.service import SyntheticDataGeneratorService
from instruction_dataset_builder.domain.models import PipelineContext

ROLE = CONFIG.role


class SyntheticDataGeneratorPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> SyntheticDataGeneratorService:
    return SyntheticDataGeneratorService(services)
