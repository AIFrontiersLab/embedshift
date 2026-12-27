"""Synthetic Data Generator.

Uses pre-trained models to generate additional instruction examples, ensuring coverage of underrepresented areas.
"""

from instruction_dataset_builder.components.synthetic_data_generator.adapter import ROLE, build
from instruction_dataset_builder.components.synthetic_data_generator.config import CONFIG, SyntheticDataGeneratorConfig
from instruction_dataset_builder.components.synthetic_data_generator.errors import SyntheticDataGeneratorError
from instruction_dataset_builder.components.synthetic_data_generator.service import SyntheticDataGeneratorService

__all__ = ["CONFIG", "ROLE", "build", "SyntheticDataGeneratorConfig", "SyntheticDataGeneratorError", "SyntheticDataGeneratorService"]
