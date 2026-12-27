"""Typed configuration: defaults in code, profiles in TOML, overrides from the environment."""

from instruction_dataset_builder.config.loader import load_settings
from instruction_dataset_builder.config.settings import Settings

__all__ = ["Settings", "load_settings"]
