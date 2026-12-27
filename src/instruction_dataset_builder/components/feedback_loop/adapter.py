"""Port and registry adapter for Feedback Loop.

Interface from the architecture specification: ``process(ctx) -> None``
"""

from __future__ import annotations

from typing import Protocol

from instruction_dataset_builder.components.feedback_loop.config import CONFIG
from instruction_dataset_builder.components.feedback_loop.service import FeedbackLoopService
from instruction_dataset_builder.domain.models import PipelineContext

ROLE = CONFIG.role


class FeedbackLoopPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> FeedbackLoopService:
    return FeedbackLoopService(services)
