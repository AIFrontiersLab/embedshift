"""Crowdsourcing Platform.

Collects raw instruction examples from users, with initial filtering for relevance and appropriateness.
"""

from instruction_dataset_builder.components.crowdsourcing_platform.adapter import ROLE, build
from instruction_dataset_builder.components.crowdsourcing_platform.config import CONFIG, CrowdsourcingPlatformConfig
from instruction_dataset_builder.components.crowdsourcing_platform.errors import CrowdsourcingPlatformError
from instruction_dataset_builder.components.crowdsourcing_platform.service import CrowdsourcingPlatformService

__all__ = ["CONFIG", "ROLE", "build", "CrowdsourcingPlatformConfig", "CrowdsourcingPlatformError", "CrowdsourcingPlatformService"]
