"""Role implementations. Components specialise one of these strategies."""

from instruction_dataset_builder.stages.answer import AnswerStage
from instruction_dataset_builder.stages.approval import ApprovalStage
from instruction_dataset_builder.stages.audit import AuditStage
from instruction_dataset_builder.stages.base import Stage, StageServices
from instruction_dataset_builder.stages.budget import BudgetStage
from instruction_dataset_builder.stages.cache import CacheStage
from instruction_dataset_builder.stages.enrich import EnrichStage
from instruction_dataset_builder.stages.fallback import FallbackStage
from instruction_dataset_builder.stages.ingest import IngestStage
from instruction_dataset_builder.stages.policy import PolicyStage
from instruction_dataset_builder.stages.retrieve import RetrieveStage
from instruction_dataset_builder.stages.score import ScoreStage

ROLE_CLASSES: dict[str, type[Stage]] = {
    "ingest": IngestStage,
    "retrieve": RetrieveStage,
    "enrich": EnrichStage,
    "score": ScoreStage,
    "cache": CacheStage,
    "policy": PolicyStage,
    "budget": BudgetStage,
    "approval": ApprovalStage,
    "fallback": FallbackStage,
    "audit": AuditStage,
    "answer": AnswerStage,
}

__all__ = ["ROLE_CLASSES", "Stage", "StageServices", *[cls.__name__ for cls in ROLE_CLASSES.values()]]
