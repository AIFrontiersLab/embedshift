"""Feedback Loop.

Continuously refines the dataset based on performance metrics and user feedback.
"""

from instruction_dataset_builder.components.feedback_loop.adapter import ROLE, build
from instruction_dataset_builder.components.feedback_loop.config import CONFIG, FeedbackLoopConfig
from instruction_dataset_builder.components.feedback_loop.errors import FeedbackLoopError
from instruction_dataset_builder.components.feedback_loop.service import FeedbackLoopService

__all__ = ["CONFIG", "ROLE", "build", "FeedbackLoopConfig", "FeedbackLoopError", "FeedbackLoopService"]
