"""Concept-specific components. Each one specialises a stage role with its own
configuration, validation, metrics, and errors."""

from instruction_dataset_builder.components.crowdsourcing_platform import adapter as _crowdsourcing_platform
from instruction_dataset_builder.components.feedback_loop import adapter as _feedback_loop
from instruction_dataset_builder.components.ranking_cache import adapter as _ranking_cache
from instruction_dataset_builder.components.synthetic_data_generator import adapter as _synthetic_data_generator
from instruction_dataset_builder.components.token_budget_governor import adapter as _token_budget_governor
from instruction_dataset_builder.components.validation_and_integration_module import adapter as _validation_and_integration_module

COMPONENT_FACTORIES = {
    "crowdsourcing_platform": (_crowdsourcing_platform.ROLE, _crowdsourcing_platform.build),
    "synthetic_data_generator": (_synthetic_data_generator.ROLE, _synthetic_data_generator.build),
    "validation_and_integration_module": (_validation_and_integration_module.ROLE, _validation_and_integration_module.build),
    "feedback_loop": (_feedback_loop.ROLE, _feedback_loop.build),
    "ranking_cache": (_ranking_cache.ROLE, _ranking_cache.build),
    "token_budget_governor": (_token_budget_governor.ROLE, _token_budget_governor.build),
}
