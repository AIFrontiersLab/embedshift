"""Static configuration for the Synthetic Data Generator component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SyntheticDataGeneratorConfig:
    name: str = "synthetic_data_generator"
    display_name: str = 'Synthetic Data Generator'
    role: str = "answer"
    interface: str = 'process(ctx) -> None'
    responsibility: str = 'Uses pre-trained models to generate additional instruction examples, ensuring coverage of underrepresented areas.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = False


CONFIG = SyntheticDataGeneratorConfig()
