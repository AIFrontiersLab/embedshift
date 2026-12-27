"""Static configuration for the Feedback Loop component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class FeedbackLoopConfig:
    name: str = "feedback_loop"
    display_name: str = 'Feedback Loop'
    role: str = "enrich"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'Continuously refines the dataset based on performance metrics and user feedback.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = False


CONFIG = FeedbackLoopConfig()
