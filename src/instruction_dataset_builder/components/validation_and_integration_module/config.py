"""Static configuration for the Validation and Integration Module component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ValidationAndIntegrationModuleConfig:
    name: str = "validation_and_integration_module"
    display_name: str = 'Validation and Integration Module'
    role: str = "enrich"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'Validates and integrates data from both sources, ensuring consistency, diversity, and quality.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = False


CONFIG = ValidationAndIntegrationModuleConfig()
