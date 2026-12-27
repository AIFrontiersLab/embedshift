"""Instruction Dataset Builder: governed reference service.

Building Robust Instruction Datasets: A Comparative Study of Approaches

Public entry points:

* ``build_container`` - wire the full object graph from settings.
* ``run`` - execute a single request and return the outcome as a dict.
"""

from instruction_dataset_builder.application.pipeline import run
from instruction_dataset_builder.container import build_container
from instruction_dataset_builder.version import __version__

__all__ = ["__version__", "build_container", "run"]
