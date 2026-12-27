"""Validation and Integration Module.

Validates and integrates data from both sources, ensuring consistency, diversity, and quality.
"""

from instruction_dataset_builder.components.validation_and_integration_module.adapter import ROLE, build
from instruction_dataset_builder.components.validation_and_integration_module.config import CONFIG, ValidationAndIntegrationModuleConfig
from instruction_dataset_builder.components.validation_and_integration_module.errors import ValidationAndIntegrationModuleError
from instruction_dataset_builder.components.validation_and_integration_module.service import ValidationAndIntegrationModuleService

__all__ = ["CONFIG", "ROLE", "build", "ValidationAndIntegrationModuleConfig", "ValidationAndIntegrationModuleError", "ValidationAndIntegrationModuleService"]
