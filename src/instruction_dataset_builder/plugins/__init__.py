"""Extension points: stage factories and lifecycle hooks."""

from instruction_dataset_builder.plugins.hooks import HookManager
from instruction_dataset_builder.plugins.registry import StageRegistry

__all__ = ["HookManager", "StageRegistry"]
