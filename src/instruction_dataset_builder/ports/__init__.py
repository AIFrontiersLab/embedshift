"""Ports: the interfaces the application core requires from the outside world.

Adapters under ``instruction_dataset_builder.adapters`` implement these protocols. The core never
imports an adapter directly; the composition root (``container.py``) wires them.
"""

from instruction_dataset_builder.ports.audit import AuditSink
from instruction_dataset_builder.ports.cache import RankingCache
from instruction_dataset_builder.ports.corpus import CorpusRepository
from instruction_dataset_builder.ports.event_bus import EventBus
from instruction_dataset_builder.ports.repository import RunRepository
from instruction_dataset_builder.ports.scorer import RelevanceScorer

__all__ = ["AuditSink", "CorpusRepository", "EventBus", "RankingCache", "RelevanceScorer", "RunRepository"]
