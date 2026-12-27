"""Stage catalog for Instruction Dataset Builder.

Declares the default stage order and registers every built-in and component stage
with the plugin registry. Imports of stage classes are deferred so configuration
modules can read ``DEFAULT_STAGE_ORDER`` without import cycles.
"""

from __future__ import annotations

DEFAULT_STAGE_ORDER = [
    "intake",
    "corpus_retrieval",
    "validation_and_integration_module",
    "feedback_loop",
    "ranking_cache",
    "crowdsourcing_platform",
    "graceful_fallback",
    "access_policy",
    "token_budget_governor",
    "synthetic_data_generator",
]

BUILTINS = {
    "intake": "ingest",
    "corpus_retrieval": "retrieve",
    "relevance_scoring": "score",
    "access_policy": "policy",
    "graceful_fallback": "fallback",
    "answer_assembly": "answer",
}

COMPONENTS = [
    {"name": 'Crowdsourcing Platform', "slug": "crowdsourcing_platform", "role": "score", "origin": "spec"},
    {"name": 'Synthetic Data Generator', "slug": "synthetic_data_generator", "role": "answer", "origin": "spec"},
    {"name": 'Validation and Integration Module', "slug": "validation_and_integration_module", "role": "enrich", "origin": "spec"},
    {"name": 'Feedback Loop', "slug": "feedback_loop", "role": "enrich", "origin": "spec"},
    {"name": 'Ranking Cache', "slug": "ranking_cache", "role": "cache", "origin": "padded"},
    {"name": 'Token Budget Governor', "slug": "token_budget_governor", "role": "budget", "origin": "padded"},
]


def register_all(registry) -> None:
    from instruction_dataset_builder.components import COMPONENT_FACTORIES
    from instruction_dataset_builder.stages import ROLE_CLASSES

    for name, role in BUILTINS.items():
        cls = ROLE_CLASSES[role]
        registry.register(name, role, lambda services, cls=cls, name=name: cls(name, services), source="builtin")
    for name, (role, factory) in COMPONENT_FACTORIES.items():
        registry.register(name, role, factory, source="component")
