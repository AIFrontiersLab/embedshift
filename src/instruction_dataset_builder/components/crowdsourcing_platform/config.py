"""Static configuration for the Crowdsourcing Platform component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CrowdsourcingPlatformConfig:
    name: str = "crowdsourcing_platform"
    display_name: str = 'Crowdsourcing Platform'
    role: str = "score"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'Collects raw instruction examples from users, with initial filtering for relevance and appropriateness.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = True


CONFIG = CrowdsourcingPlatformConfig()
