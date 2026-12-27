"""Port and registry adapter for Crowdsourcing Platform.

Interface from the architecture specification: ``process(ctx) -> None``
"""

from __future__ import annotations

from typing import Protocol

from instruction_dataset_builder.components.crowdsourcing_platform.config import CONFIG
from instruction_dataset_builder.components.crowdsourcing_platform.service import CrowdsourcingPlatformService
from instruction_dataset_builder.domain.models import PipelineContext

ROLE = CONFIG.role


class CrowdsourcingPlatformPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> CrowdsourcingPlatformService:
    return CrowdsourcingPlatformService(services)
